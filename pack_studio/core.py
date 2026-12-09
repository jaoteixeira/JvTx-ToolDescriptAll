"""Leitura, extração e reempacotamento de packs .hf/.pf.

Dois formatos de índice são suportados, escolhidos automaticamente:

* indice  - .hf com versão, contagem e entradas de 24 bytes
            (flag, tamanho, tamanho, hash, offset).
* varredura - .hf ausente ou em formato desconhecido: o .pf é percorrido e cada
            arquivo é localizado pelo seu cabeçalho de 268 bytes
            (caminho com XOR 0xD0, flags, tamanho do nome).

Nomes: o .hf guarda só o hash do caminho. O nome vem do cabeçalho no .pf, quando
existe, ou de uma lista de caminhos conhecidos (embutida + a do usuário).
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
import fnmatch
import os
from pathlib import Path
import struct
import sys
from typing import BinaryIO, Callable

from .i18n import PackError, t

HEADER = 268
XOR = 0xD0
BLOCK = 16 * 1024 * 1024
UNNAMED_DIR = "__sem_nome__"
USER_NAMES = "nomes.txt"
BUNDLED_NAMES = "caminhos.txt"
INVALID = set('<>:"|?*')
MARKERS = tuple(bytes(b ^ XOR for b in p) for p in (b"data\\", b"Data\\", b"DATA\\"))
MAGIC = (
    (b"Gamebryo File Format", ".nif"), (b"NetImmerse File Format", ".nif"),
    (b"Gamebryo KFM", ".kfm"), (b"DDS ", ".dds"), (b"\x89PNG", ".png"),
    (b"\xff\xd8\xff", ".jpg"), (b"BM", ".bmp"), (b"RIFF", ".wav"),
    (b"OggS", ".ogg"), (b"ID3", ".mp3"), (b"<?xml", ".xml"), (b"PK\x03\x04", ".zip"),
)

Log = Callable[[str], None]
Progress = Callable[[int, int], None]


@dataclass
class Item:
    offset: int          # início do conteúdo no .pf
    size: int
    path: str            # Data\...
    hash: int | None = None
    named: bool = True


# ---------------------------------------------------------------- utilidades

def path_hash(path: str) -> int:
    """Hash usado no .hf: djb2 do caminho em minúsculas, ignorando '.', '\\' e '/'."""
    h = 5381
    for c in path.lower():
        if c not in ".\\/":
            h = (h * 33 + ord(c)) & 0xFFFFFFFF
    return h


def guess_ext(head: bytes) -> str:
    for magic, ext in MAGIC:
        if head.startswith(magic):
            return ext
    return ".bin"


def normalize(path: str) -> str | None:
    """Recorta 'Data\\...' de um caminho qualquer; None se não houver."""
    path = path.strip().strip('"').replace("/", "\\")
    i = path.lower().find("data\\")
    if i < 0:
        return None
    path = "Data" + path[i + 4:]
    parts = path.split("\\")
    if len(parts) < 2 or any(p in ("", ".", "..") for p in parts) or any(c in INVALID for c in path):
        return None
    return path


def parse_header(buf: bytes, start: int = 0) -> str | None:
    """Caminho do cabeçalho de 268 bytes em buf[start:], ou None."""
    if start < 0 or start + HEADER > len(buf):
        return None
    flags, n = struct.unpack_from("<Ii", buf, start + 260)
    if flags != 0 or not 5 <= n <= 259:
        return None
    raw = bytes(b ^ XOR for b in buf[start:start + n])
    if not raw.lower().startswith(b"data\\") or any(b < 32 for b in raw):
        return None
    try:
        text = raw.decode("cp949")
    except UnicodeDecodeError:
        return None
    path = normalize(text)
    if not path or "." not in path.rsplit("\\", 1)[-1]:
        return None
    return path


def app_dir() -> Path:
    return Path(sys.executable).parent if getattr(sys, "frozen", False) else Path(__file__).parent


def resource(name: str) -> Path:
    return Path(getattr(sys, "_MEIPASS", Path(__file__).parent)) / name


# ---------------------------------------------------------------- nomes

def read_name_source(src: Path) -> list[str]:
    """Caminhos de um .csv (coluna path), .txt (um por linha) ou pasta."""
    out: list[str] = []
    if src.is_dir():
        for f in src.rglob("*"):
            if f.is_file() and (n := normalize(str(f))):
                out.append(n)
    elif src.suffix.lower() == ".csv":
        with src.open(newline="", encoding="utf-8-sig", errors="replace") as fh:
            rows = list(csv.reader(fh))
        col = None
        if rows:
            col = next((k for k, h in enumerate(rows[0]) if h.strip().lower() == "path"), None)
        for row in rows[1:] if col is not None else rows:
            cells = [row[col]] if col is not None and col < len(row) else row
            for cell in cells:
                if n := normalize(cell):
                    out.append(n)
                    break
    elif src.is_file():
        for line in src.read_text(encoding="utf-8", errors="replace").splitlines():
            if n := normalize(line):
                out.append(n)
    return out


class Names:
    """Mapa hash -> caminho: lista embutida + nomes.txt do usuário."""

    def __init__(self, extra: list[Path] | None = None, log: Log = print):
        self.by_hash: dict[int, str] = {}
        self.user_file = app_dir() / USER_NAMES
        self.add(read_name_source(resource(BUNDLED_NAMES)), save=False)
        self.add(read_name_source(self.user_file), save=False)
        for src in extra or []:
            got = read_name_source(src)
            log(t("names_from", name=src.name, n=len(got)))
            self.add(got)

    def add(self, paths: list[str], save: bool = True) -> int:
        new = []
        for p in paths:
            h = path_hash(p)
            if h not in self.by_hash:
                self.by_hash[h] = p
                new.append(p)
        if save and new:
            try:
                with self.user_file.open("a", encoding="utf-8") as fh:
                    fh.writelines(p + "\n" for p in new)
            except OSError:
                pass  # pasta somente leitura: os nomes valem só nesta sessão
        return len(new)


# ---------------------------------------------------------------- índice .hf

def read_hf(hf: Path) -> tuple[int, list[tuple[int, int, int]]] | None:
    """(versão, [(hash, offset, tamanho)]) de um .hf no formato de índice, ou None."""
    try:
        data = hf.read_bytes()
    except OSError:
        return None
    if len(data) < 8:
        return None
    version, count = struct.unpack_from("<II", data, 0)
    if 8 + 24 * count != len(data):
        return None
    rows = []
    for i in range(count):
        _flag, size, size2, h, off = struct.unpack_from("<IIIIQ", data, 8 + i * 24)
        if size != size2:
            return None
        rows.append((h, off, size))
    return version, rows


def detect(pf: Path, hf: Path | None) -> str:
    return "indice" if hf and read_hf(hf) is not None else "varredura"


def items_from_hf(pf: Path, hf: Path, names: Names, log: Log) -> list[Item]:
    _version, rows = read_hf(hf) or (0, [])
    pf_size = pf.stat().st_size
    items: list[Item] = []
    bad = 0
    with pf.open("rb") as s:
        for h, off, size in sorted(rows, key=lambda r: r[1]):
            if off + size > pf_size:
                bad += 1
                continue
            path = None
            if off >= HEADER:
                s.seek(off - HEADER)
                path = parse_header(s.read(HEADER))
                if path and path_hash(path) != h:
                    path = None  # cabeçalho de outro arquivo
            path = path or names.by_hash.get(h)
            if path:
                items.append(Item(off, size, path, h))
            else:
                s.seek(off)
                ext = guess_ext(s.read(32))
                items.append(Item(off, size, f"Data\\{UNNAMED_DIR}\\{h:08X}{ext}", h, False))
    if bad:
        log(t("out_of_bounds", n=bad))
    names.add([i.path for i in items if i.named])
    return items


# ---------------------------------------------------------------- varredura do .pf

def scan(stream: BinaryIO, log: Log, progress: Progress | None = None,
         total_hint: int = 0) -> list[tuple[int, int, str]]:
    """[(offset_do_cabeçalho, tamanho_do_conteúdo, caminho)] de todo o .pf."""
    found: list[tuple[int, int, str]] = []
    carry, total, prev = b"", 0, None
    while block := stream.read(BLOCK):
        data = carry + block
        base = total - len(carry)
        limit = max(0, len(data) - (HEADER - 1))
        at = 0
        while at < limit:
            hits = [p for m in MARKERS if (p := data.find(m, at, limit)) >= 0]
            if not hits:
                break
            pos = min(hits)
            at = pos + 1
            path = parse_header(data, pos)
            if path is None:
                continue
            absolute = base + pos
            if prev is not None:
                size = absolute - prev[0] - HEADER
                if size < 0:
                    continue
                found.append((prev[0], size, prev[1]))
            prev = (absolute, path)
        total += len(block)
        carry = data[limit:]
        if progress:
            progress(total, total_hint)
    if prev is None:
        raise PackError("err_no_headers")
    found.append((prev[0], total - prev[0] - HEADER, prev[1]))
    return found


def items_from_scan(pf: Path, names: Names, log: Log, all_versions: bool,
                    progress: Progress | None) -> list[Item]:
    log(t("scanning"))
    with pf.open("rb") as s:
        found = scan(s, log, progress, pf.stat().st_size)
    if not all_versions:
        latest: dict[str, tuple[int, int, str]] = {}
        for f in found:
            latest[f[2].lower()] = f
        found = sorted(latest.values())
    seen: dict[str, int] = {}
    items = []
    for off, size, path in found:
        key = path.lower()
        seen[key] = seen.get(key, 0) + 1
        out = path
        if all_versions and seen[key] > 1:
            head, _, name = path.rpartition("\\")
            out = f"{head}\\{off:012d}_{name}"
        items.append(Item(off + HEADER, size, out, path_hash(path)))
    names.add([p for _, _, p in found])
    return items


# ---------------------------------------------------------------- API principal

def load(pf: Path, hf: Path | None = None, mode: str = "auto", log: Log = print,
         all_versions: bool = False, extra_names: list[Path] | None = None,
         progress: Progress | None = None) -> tuple[str, list[Item]]:
    if not pf.is_file():
        raise FileNotFoundError(pf)
    if hf is None:
        candidate = pf.with_suffix(".hf")
        hf = candidate if candidate.is_file() else None
    names = Names(extra_names, log)
    if mode == "auto":
        mode = detect(pf, hf)
    if mode == "indice":
        if hf is None or read_hf(hf) is None:
            raise PackError("err_bad_index", path=str(hf))
        items = items_from_hf(pf, hf, names, log)
    else:
        items = items_from_scan(pf, names, log, all_versions, progress)
    unnamed = sum(not i.named for i in items)
    log(t("summary", name=pf.name, count=len(items), named=len(items) - unnamed)
        + (t("summary_hash", n=unnamed) if unnamed else ""))
    return mode, items


def matches(path: str, patterns: list[str]) -> bool:
    if not patterns:
        return True
    p = path.replace("/", "\\").lower()
    return any(fnmatch.fnmatchcase(p, pat.replace("/", "\\").lower()) for pat in patterns)


def safe_target(root: Path, path: str) -> Path:
    parts = path.replace("/", "\\").split("\\")
    if any(p in ("", ".", "..") for p in parts) or any(c in INVALID for c in path):
        raise PackError("err_unsafe", path=path)
    target = root.joinpath(*parts)
    r = root.resolve()
    if os.path.commonpath((str(r), str(target.resolve()))) != str(r):
        raise PackError("err_unsafe", path=path)
    return target


def extract(pf: Path, items: list[Item], out: Path, overwrite: bool = False,
            progress: Progress | None = None) -> tuple[int, int]:
    out.mkdir(parents=True, exist_ok=True)
    done = skipped = 0
    ordered = sorted(items, key=lambda i: i.offset)
    with pf.open("rb") as s:
        for n, item in enumerate(ordered, 1):
            target = safe_target(out, item.path)
            if target.exists() and not overwrite:
                skipped += 1
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                s.seek(item.offset)
                tmp = target.with_name(target.name + ".partial")
                with tmp.open("wb") as sink:
                    left = item.size
                    while left:
                        chunk = s.read(min(BLOCK, left))
                        if not chunk:
                            raise PackError("err_truncated", path=item.path)
                        sink.write(chunk)
                        left -= len(chunk)
                os.replace(tmp, target)
                done += 1
            if progress and (n % 200 == 0 or n == len(ordered)):
                progress(n, len(ordered))
    return done, skipped


def repack(pf: Path, hf: Path, folder: Path, log: Log = print) -> tuple[int, int]:
    """Anexa ao .pf os arquivos de uma pasta (com Data/...) e atualiza o .hf.

    Os dados antigos continuam no .pf. O .hf original é salvo em .hf.bak antes
    da primeira alteração.
    """
    parsed = read_hf(hf)
    if parsed is None:
        raise PackError("err_repack_index")
    version, _ = parsed
    raw = hf.read_bytes()
    count = struct.unpack_from("<I", raw, 4)[0]
    entries = [list(struct.unpack_from("<IIIIQ", raw, 8 + i * 24)) for i in range(count)]
    index = {e[3]: k for k, e in enumerate(entries)}
    files = []
    for f in folder.rglob("*"):
        if f.is_file() and not f.name.endswith(".partial"):
            p = normalize(str(f.relative_to(folder.parent)))
            if p:
                files.append((f, p))
    if not files:
        raise PackError("err_repack_folder")
    backup = hf.with_name(hf.name + ".bak")
    if not backup.exists():
        backup.write_bytes(raw)
        log(t("backup", name=backup.name))
    replaced = added = 0
    with pf.open("ab") as out:
        for n, (f, path) in enumerate(files, 1):
            name = path.encode("cp949")
            if len(name) > 259:
                log(t("long_path", path=path))
                continue
            data = f.read_bytes()
            header = bytes(b ^ XOR for b in name).ljust(260, b"\0") + struct.pack("<Ii", 0, len(name))
            start = out.tell()
            out.write(header)
            out.write(data)
            h = path_hash(path)
            entry = [1, len(data), len(data), h, start + HEADER]
            if h in index:
                entries[index[h]] = entry
                replaced += 1
            else:
                index[h] = len(entries)
                entries.append(entry)
                added += 1
            if n % 200 == 0:
                log(t("repacking_n", n=n, t=len(files)))
    tmp = hf.with_name(hf.name + ".tmp")
    tmp.write_bytes(struct.pack("<II", version, len(entries))
                    + b"".join(struct.pack("<IIIIQ", *e) for e in entries))
    os.replace(tmp, hf)
    return replaced, added


def write_csv(items: list[Item], dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["path", "offset", "size", "hash", "named"])
        for i in items:
            w.writerow([i.path, i.offset, i.size, "" if i.hash is None else f"{i.hash:08X}", int(i.named)])
