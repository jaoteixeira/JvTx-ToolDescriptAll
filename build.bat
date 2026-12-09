@echo off
cd /d "%~dp0"
py -3 -m PyInstaller --noconfirm --onefile --windowed --name "JvTx-ToolDescriptAll" --icon "assets\icon.ico" ^
  --add-data "assets\icon.ico;." ^
  --add-data "pack_studio\ui.html;." ^
  --add-data "pack_studio\caminhos.txt;." ^
  main.py
