"""JvTx - ToolDescriptAll — sem argumentos abre a janela; com argumentos usa a linha de comando."""

import sys


def attach_console() -> None:
    """No exe com janela, reaproveita o console de quem chamou para mostrar a saída."""
    if not getattr(sys, "frozen", False) or sys.platform != "win32":
        return
    import ctypes
    if ctypes.windll.kernel32.AttachConsole(-1):
        sys.stdout = open("CONOUT$", "w", encoding="utf-8", errors="replace")
        sys.stderr = sys.stdout
        print()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        attach_console()
        from pack_studio.cli import main
        code = main(sys.argv[1:])
        sys.stdout.flush()
        raise SystemExit(code)
    from pack_studio.gui import run
    run()
