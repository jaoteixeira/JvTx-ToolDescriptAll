"""Janela do JvTx - ToolDescriptAll (pywebview + WebView2)."""

from __future__ import annotations

import json
import os
from pathlib import Path
import threading
import webbrowser

from . import core, i18n
from .i18n import t

DISCORD = "https://discord.gg/47pVWP7Tr"
WINDOW = None


def js(fn: str, *args) -> None:
    if WINDOW is not None:
        WINDOW.evaluate_js(f"{fn}({','.join(json.dumps(a) for a in args)})")


def log(msg: str) -> None:
    js("onLog", msg)


class Api:
    def __init__(self) -> None:
        self.packs: dict[str, dict] = {}
        self.extra_names: list[Path] = []
        self.busy = False

    def _dialog(self, kind, types=()):
        res = WINDOW.create_file_dialog(kind, file_types=types)
        if not res:
            return None
        return Path(res[0] if isinstance(res, (list, tuple)) else res)

    # ---------- seleção
    def pick_pack(self, slot: str):
        import webview
        f = self._dialog(webview.OPEN_DIALOG, (f"{t('dlg_pack')} (*.hf;*.pf)", f"{t('dlg_all')} (*.*)"))
        if f:
            self._open(slot, f)

    def pick_data(self):
        import webview
        d = self._dialog(webview.FOLDER_DIALOG)
        if not d:
            return
        hits = 0
        for slot in ("01", "03"):
            f = next((x for x in d.iterdir() if x.name.lower() == f"pack{slot}.pf"), None)
            if f:
                self._open(slot, f, queue=True)
                hits += 1
        if not hits:
            log(t("no_packs_in", path=str(d)))
        self._drain()

    def add_names(self):
        import webview
        f = self._dialog(webview.OPEN_DIALOG, (f"{t('dlg_list')} (*.csv;*.txt)", f"{t('dlg_all')} (*.*)"))
        if f:
            self.extra_names.append(f)
            log(t("list_added", name=f.name))

    def get_lang(self):
        return i18n.LANG

    def set_lang(self, lang: str):
        i18n.set_lang(lang)

    def ready(self):
        log(t("ready"))

    def open_link(self):
        webbrowser.open(DISCORD)

    def open_folder(self, path: str):
        if Path(path).is_dir():
            os.startfile(path)  # noqa: S606 - pasta escolhida pelo usuário

    # ---------- carregamento
    _queue: list[str] = []

    def _open(self, slot: str, f: Path, queue: bool = False):
        pf = f.with_suffix(".pf")
        if not pf.is_file():
            pf = next((x for x in f.parent.iterdir() if x.name.lower() == f.stem.lower() + ".pf"), pf)
        if not pf.is_file():
            log(t("pf_missing", name=f.name))
            return
        hf = next((x for x in pf.parent.iterdir() if x.name.lower() == pf.stem.lower() + ".hf"), None)
        self.packs[slot] = {"pf": pf, "hf": hf, "items": [], "mode": None}
        self._queue.append(slot)
        if not queue:
            self._drain()

    def _drain(self):
        if self._queue and not self.busy:
            self.reload(self._queue.pop(0))

    def reload(self, slot: str):
        p = self.packs.get(slot)
        if not p or not self._begin():
            return
        js("onPackState", slot, {"pf": str(p["pf"]), "state": "loading"})

        def work():
            try:
                mode, items = core.load(p["pf"], p["hf"], "auto", log, False, self.extra_names,
                                        lambda n, t: js("onProgress", n, t))
                p["items"], p["mode"] = items, mode
                rows = [[i.path, i.size, int(i.named)] for i in items]
                js("onPackLoaded", slot, {
                    "pf": str(p["pf"]), "mode": mode, "count": len(rows),
                    "named": sum(r[2] for r in rows), "bytes": sum(r[1] for r in rows),
                    "repack": mode == "indice",
                }, rows)
            except Exception as e:  # noqa: BLE001 - mostrar qualquer falha
                log(t("open_error", slot=slot, err=str(e)))
                js("onPackState", slot, {"pf": str(p["pf"]), "state": "error"})
            finally:
                js("onProgress", 0, 0)
                self._end()
                self._drain()

        threading.Thread(target=work, daemon=True).start()

    # ---------- ações
    def _begin(self) -> bool:
        if self.busy:
            log(t("wait"))
            return False
        self.busy = True
        js("onBusy", True)
        return True

    def _end(self):
        self.busy = False
        js("onBusy", False)

    # ---------- destino da extração
    def _settings_file(self) -> Path:
        return core.app_dir() / "settings.json"

    def get_output(self) -> str:
        try:
            saved = json.loads(self._settings_file().read_text(encoding="utf-8")).get("output", "")
        except (OSError, ValueError):
            saved = ""
        return saved or str(Path.home() / "Documents" / "ToolDescriptAll")

    def pick_output(self):
        import webview
        d = self._dialog(webview.FOLDER_DIALOG)
        if not d:
            return None
        try:
            self._settings_file().write_text(json.dumps({"output": str(d)}), encoding="utf-8")
        except OSError:
            pass
        return str(d)

    def extract(self, slot: str, indices, overwrite: bool, out_dir: str = ""):
        p = self.packs.get(slot)
        if not p or not p["items"]:
            log(t("load_first"))
            return
        out = Path(out_dir or self.get_output())
        if not self._begin():
            return
        items = p["items"] if indices is None else [p["items"][i] for i in indices]

        def work():
            try:
                log(t("extracting", n=len(items), slot=slot))
                done, skipped = core.extract(p["pf"], items, out, overwrite,
                                             lambda n, t: js("onProgress", n, t))
                log(t("extract_done", done=done, skipped=skipped))
                js("onDone", str(out))
            except Exception as e:  # noqa: BLE001
                log(t("extract_error", err=str(e)))
            finally:
                self._end()

        threading.Thread(target=work, daemon=True).start()

    def repack(self, slot: str):
        import webview
        p = self.packs.get(slot)
        if not p or p.get("mode") != "indice":
            log(t("err_repack_index"))
            return
        folder = self._dialog(webview.FOLDER_DIALOG)
        if not folder or not self._begin():
            return

        def work():
            try:
                log(t("repacking", path=str(folder), slot=slot))
                rep, add = core.repack(p["pf"], p["hf"], folder, log)
                log(t("repack_done", rep=rep, add=add))
            except Exception as e:  # noqa: BLE001
                log(t("repack_error", err=str(e)))
            finally:
                self._end()
            self.reload(slot)

        threading.Thread(target=work, daemon=True).start()


def run() -> None:
    global WINDOW
    import webview
    i18n.set_lang(i18n.detect_lang())
    WINDOW = webview.create_window(
        "JvTx - ToolDescriptAll", url=str(core.resource("ui.html")), js_api=Api(),
        width=1180, height=760, min_size=(940, 600), background_color="#0b0f1e")
    icon = core.resource("icon.ico")
    if not icon.is_file():
        icon = core.resource("../assets/icon.ico")
    webview.start(icon=str(icon) if icon.is_file() else None)
