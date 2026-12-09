"""Textos do motor e da janela em inglês, português, espanhol e coreano."""

from __future__ import annotations

import locale

LANGS = ("en", "pt", "es", "ko")
LANG = "en"

MSG: dict[str, dict[str, str]] = {
    "scanning": {
        "en": "No readable index: scanning the .pf (large packs take a while)...",
        "pt": "Sem índice legível: percorrendo o .pf (pode demorar em packs grandes)...",
        "es": "Sin índice legible: recorriendo el .pf (puede tardar en packs grandes)...",
        "ko": "읽을 수 있는 인덱스가 없습니다: .pf를 스캔하는 중 (큰 팩은 시간이 걸립니다)...",
    },
    "summary": {
        "en": "{name}: {count} files, {named} named",
        "pt": "{name}: {count} arquivos, {named} com nome",
        "es": "{name}: {count} archivos, {named} con nombre",
        "ko": "{name}: 파일 {count}개, 이름 확인 {named}개",
    },
    "summary_hash": {
        "en": ", {n} identified by hash",
        "pt": ", {n} identificados por hash",
        "es": ", {n} identificados por hash",
        "ko": ", 해시로 식별 {n}개",
    },
    "out_of_bounds": {
        "en": "Warning: {n} entries point outside the .pf and were skipped",
        "pt": "Aviso: {n} entradas apontam para fora do .pf e foram ignoradas",
        "es": "Aviso: {n} entradas apuntan fuera del .pf y se omitieron",
        "ko": "경고: {n}개 항목이 .pf 범위를 벗어나 건너뛰었습니다",
    },
    "names_from": {
        "en": "Names from {name}: {n}", "pt": "Nomes de {name}: {n}",
        "es": "Nombres de {name}: {n}", "ko": "{name}에서 이름 {n}개",
    },
    "backup": {
        "en": "Index backup created: {name}", "pt": "Backup do índice criado: {name}",
        "es": "Copia del índice creada: {name}", "ko": "인덱스 백업 생성: {name}",
    },
    "long_path": {
        "en": "Skipped (path too long): {path}", "pt": "Ignorado (caminho longo demais): {path}",
        "es": "Omitido (ruta demasiado larga): {path}", "ko": "건너뜀 (경로가 너무 김): {path}",
    },
    "repacking_n": {
        "en": "Repacking {n}/{t}", "pt": "Reempacotando {n}/{t}",
        "es": "Reempaquetando {n}/{t}", "ko": "리팩 중 {n}/{t}",
    },
    "err_no_headers": {
        "en": "no file header found in the .pf", "pt": "nenhum cabeçalho de arquivo encontrado no .pf",
        "es": "no se encontró ninguna cabecera de archivo en el .pf", "ko": ".pf에서 파일 헤더를 찾을 수 없습니다",
    },
    "err_bad_index": {
        "en": "unknown .hf index format: {path}", "pt": "índice .hf em formato desconhecido: {path}",
        "es": "formato de índice .hf desconocido: {path}", "ko": "알 수 없는 .hf 인덱스 형식: {path}",
    },
    "err_repack_index": {
        "en": "repacking requires a pack with a .hf index", "pt": "reempacotar exige um pack com índice .hf",
        "es": "reempaquetar requiere un pack con índice .hf", "ko": "리팩하려면 .hf 인덱스가 있는 팩이 필요합니다",
    },
    "err_repack_folder": {
        "en": "the folder must contain files inside Data/...",
        "pt": "a pasta precisa conter arquivos dentro de Data/...",
        "es": "la carpeta debe contener archivos dentro de Data/...",
        "ko": "폴더 안에 Data/... 경로의 파일이 있어야 합니다",
    },
    "err_unsafe": {
        "en": "unsafe path: {path}", "pt": "caminho inseguro: {path}",
        "es": "ruta insegura: {path}", "ko": "안전하지 않은 경로: {path}",
    },
    "err_truncated": {
        "en": "the .pf ended before the end of {path}", "pt": "o .pf terminou antes do fim de {path}",
        "es": "el .pf terminó antes del final de {path}", "ko": "{path}의 끝 전에 .pf가 끝났습니다",
    },
    # ---- janela
    "ready": {
        "en": "Ready. Select Pack01 and Pack03, or open the client's Data folder.",
        "pt": "Pronto. Selecione o Pack01 e o Pack03, ou abra a pasta Data do cliente.",
        "es": "Listo. Selecciona Pack01 y Pack03, o abre la carpeta Data del cliente.",
        "ko": "준비 완료. Pack01과 Pack03을 선택하거나 클라이언트의 Data 폴더를 여세요.",
    },
    "no_packs_in": {
        "en": "No Pack01/Pack03 found in {path}", "pt": "Nenhum Pack01/Pack03 encontrado em {path}",
        "es": "No se encontró Pack01/Pack03 en {path}", "ko": "{path}에서 Pack01/Pack03을 찾을 수 없습니다",
    },
    "list_added": {
        "en": "List added: {name}. Reload the pack to apply.",
        "pt": "Lista adicionada: {name}. Recarregue o pack para aplicar.",
        "es": "Lista añadida: {name}. Recarga el pack para aplicarla.",
        "ko": "목록 추가됨: {name}. 적용하려면 팩을 다시 불러오세요.",
    },
    "pf_missing": {
        "en": ".pf file not found for {name}", "pt": "Arquivo .pf não encontrado para {name}",
        "es": "No se encontró el archivo .pf de {name}", "ko": "{name}의 .pf 파일을 찾을 수 없습니다",
    },
    "open_error": {
        "en": "Error opening Pack{slot}: {err}", "pt": "Erro ao abrir Pack{slot}: {err}",
        "es": "Error al abrir Pack{slot}: {err}", "ko": "Pack{slot} 열기 오류: {err}",
    },
    "wait": {
        "en": "Please wait for the current operation to finish.",
        "pt": "Aguarde a operação atual terminar.",
        "es": "Espera a que termine la operación actual.",
        "ko": "현재 작업이 끝날 때까지 기다려 주세요.",
    },
    "load_first": {
        "en": "Load a pack first.", "pt": "Carregue um pack primeiro.",
        "es": "Primero carga un pack.", "ko": "먼저 팩을 불러오세요.",
    },
    "extracting": {
        "en": "Extracting {n} files from Pack{slot}...", "pt": "Extraindo {n} arquivos de Pack{slot}...",
        "es": "Extrayendo {n} archivos de Pack{slot}...", "ko": "Pack{slot}에서 파일 {n}개 추출 중...",
    },
    "extract_done": {
        "en": "Done: {done} extracted, {skipped} already existed.",
        "pt": "Concluído: {done} extraídos, {skipped} já existiam.",
        "es": "Listo: {done} extraídos, {skipped} ya existían.",
        "ko": "완료: {done}개 추출, {skipped}개는 이미 있음.",
    },
    "extract_error": {
        "en": "Extraction error: {err}", "pt": "Erro na extração: {err}",
        "es": "Error en la extracción: {err}", "ko": "추출 오류: {err}",
    },
    "repacking": {
        "en": "Repacking {path} into Pack{slot}...", "pt": "Reempacotando {path} em Pack{slot}...",
        "es": "Reempaquetando {path} en Pack{slot}...", "ko": "{path}을(를) Pack{slot}에 리팩 중...",
    },
    "repack_done": {
        "en": "Repacked: {rep} replaced, {add} new.", "pt": "Reempacotado: {rep} substituídos, {add} novos.",
        "es": "Reempaquetado: {rep} reemplazados, {add} nuevos.", "ko": "리팩 완료: {rep}개 교체, {add}개 추가.",
    },
    "repack_error": {
        "en": "Repack error: {err}", "pt": "Erro ao reempacotar: {err}",
        "es": "Error al reempaquetar: {err}", "ko": "리팩 오류: {err}",
    },
    "dlg_pack": {"en": "Pack", "pt": "Pack", "es": "Pack", "ko": "팩"},
    "dlg_all": {"en": "All files", "pt": "Todos", "es": "Todos", "ko": "모든 파일"},
    "dlg_list": {"en": "Path list", "pt": "Lista de caminhos", "es": "Lista de rutas", "ko": "경로 목록"},
}


def detect_lang() -> str:
    try:
        code = (locale.getlocale()[0] or "").lower()
    except (ValueError, TypeError):
        code = ""
    for prefix, lang in (("pt", "pt"), ("portuguese", "pt"), ("es", "es"), ("spanish", "es"),
                         ("ko", "ko"), ("korean", "ko")):
        if code.startswith(prefix):
            return lang
    return "en"


def set_lang(lang: str) -> None:
    global LANG
    LANG = lang if lang in LANGS else "en"


def t(key: str, **kw) -> str:
    for k, v in kw.items():
        if isinstance(v, int):
            kw[k] = f"{v:,}"
    entry = MSG.get(key, {})
    return entry.get(LANG, entry.get("en", key)).format(**kw)


class PackError(ValueError):
    """Erro com mensagem traduzida."""

    def __init__(self, key: str, **kw):
        super().__init__(t(key, **kw))
