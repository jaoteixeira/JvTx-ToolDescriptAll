"""JvTx - ToolDescriptAll command line."""

from __future__ import annotations

import argparse
from pathlib import Path
import struct
import sys

from . import core, i18n


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="JvTx-ToolDescriptAll",
                                description="Universal .hf/.pf pack extractor — made by JvTx")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, help_text in (("info", "show the detected format"),
                            ("list", "save the file list as CSV"),
                            ("extract", "extract files"),
                            ("repack", "append a folder to the pack and update the .hf")):
        s = sub.add_parser(name, help=help_text)
        s.add_argument("--pf", type=Path, required=True, help=".pf file")
        s.add_argument("--hf", type=Path, help=".hf file (default: same name as the .pf)")
        if name in ("list", "extract"):
            s.add_argument("--mode", choices=("auto", "indice", "varredura"), default="auto",
                           help="auto (default), indice (.hf index) or varredura (scan the .pf)")
            s.add_argument("--all-versions", action="store_true",
                           help="scan mode: keep every copy of the same path")
            s.add_argument("--names", type=Path, action="append", default=[],
                           help="extra path list (.csv, .txt or folder)")
        if name == "list":
            s.add_argument("--csv", type=Path, required=True)
        if name == "extract":
            s.add_argument("--out", type=Path, required=True)
            s.add_argument("--path", action="append", default=[], help=r"filter, e.g. data\bin\table\*")
            s.add_argument("--overwrite", action="store_true")
            s.add_argument("--no-unnamed", action="store_true", help="skip unnamed files")
        if name == "repack":
            s.add_argument("--folder", type=Path, required=True, help="Data folder with the files")
    a = p.parse_args(argv)
    i18n.set_lang(i18n.detect_lang())
    try:
        hf = a.hf or a.pf.with_suffix(".hf")
        if a.cmd == "info":
            print(f"Format: {core.detect(a.pf, hf if hf.is_file() else None)}")
            return 0
        if a.cmd == "repack":
            rep, add = core.repack(a.pf, hf, a.folder)
            print(i18n.t("repack_done", rep=rep, add=add))
            return 0
        _mode, items = core.load(a.pf, hf if hf.is_file() else None, a.mode, print,
                                 a.all_versions, a.names)
        if a.cmd == "list":
            core.write_csv(items, a.csv)
            print(f"List saved to {a.csv}")
            return 0
        chosen = [i for i in items if core.matches(i.path, a.path) and (i.named or not a.no_unnamed)]
        if not chosen:
            raise ValueError("no file matches the filter")
        done, skipped = core.extract(a.pf, chosen, a.out, a.overwrite,
                                     lambda n, t: print(f"{n:,}/{t:,}", end="\r"))
        print("\n" + i18n.t("extract_done", done=done, skipped=skipped) + f" -> {a.out}")
        return 0
    except (OSError, ValueError, EOFError, struct.error) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2
