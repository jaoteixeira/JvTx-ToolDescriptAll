# JvTx - ToolDescriptAll

Universal extractor for `.hf` / `.pf` packs (Pack01, Pack03 and others), with a graphical interface and a command line.

**Made by JvTx** · [Discord](https://discord.gg/47pVWP7Tr)

Interface: English · Português (BR) · Español · 한국어

---

> [!WARNING]
> **Antivirus / SmartScreen:** some antivirus programs and Windows SmartScreen may flag the `.exe`. This is a **false positive**, common in Python apps packed with PyInstaller that have no paid **code-signing certificate**. The full source code is here, so you can review it or build the exe yourself (`build.bat`). If Windows shows "Windows protected your PC", click **More info → Run anyway**.
>
> 🇧🇷 **Antivírus:** é normal alguns antivírus/SmartScreen acusarem o `.exe`. É **falso positivo**, comum em apps Python empacotados com PyInstaller sem **certificado de assinatura digital** (pago). O código-fonte completo está aqui; você pode conferir ou compilar o exe você mesmo. No aviso do Windows, clique em **Mais informações → Executar assim mesmo**.
>
> 🇪🇸 **Antivirus:** es normal que algunos antivirus/SmartScreen marquen el `.exe`. Es un **falso positivo**, común en apps Python empaquetadas con PyInstaller sin **certificado de firma de código**. El código fuente completo está aquí. En el aviso de Windows, haz clic en **Más información → Ejecutar de todas formas**.
>
> 🇰🇷 **백신 경고:** 일부 백신/SmartScreen이 `.exe`를 탐지할 수 있습니다. 코드 서명 인증서가 없는 PyInstaller 앱에서 흔한 **오탐**입니다. 전체 소스 코드가 공개되어 있습니다. Windows 경고 창에서 **추가 정보 → 실행**을 누르세요.

## English

### Features

- Opens **Pack01** and **Pack03**, or any `.hf`/`.pf` pair. **Open Data folder** loads both at once.
- Detects the format automatically:
  - **.hf index**: reads the offset, size and hash of every file from the index.
  - **.pf scan**: when the `.hf` is missing or in an unknown format, walks the `.pf` and finds each file by its header.
- Resolves names from the index hashes, using the built-in path list plus your own `nomes.txt`. Every pack you open teaches the program new names.
- **Category tabs** built from the pack's own folders (models, maps, quests, effects, interface…), each with its file count.
- Click to mark files, Shift+click for ranges, **Select all** / **Clear**, a header checkbox for the whole tab, search, and All / Named / Hash filters.
- **Destination** folder chosen once and remembered.
- **Extract selected**, **Extract whole pack** and **Repack folder**. Before the first change, repacking creates a `.hf.bak` backup.
- Built-in step-by-step tutorial (the **?** button).
- Files without a known name are saved as `Data\__sem_nome__\HASH.ext`, with the extension guessed from the content.

### Usage

Download `JvTx-ToolDescriptAll.exe` from **Releases** and run it. Windows 10/11 with WebView2 is required; Windows 11 already includes it.

```powershell
JvTx-ToolDescriptAll.exe info    --pf "C:\Game\Data\Pack01.pf"
JvTx-ToolDescriptAll.exe list    --pf "C:\Game\Data\Pack01.pf" --csv files.csv
JvTx-ToolDescriptAll.exe extract --pf "C:\Game\Data\Pack01.pf" --out C:\out --path "data\bin\table\*"
JvTx-ToolDescriptAll.exe repack  --pf "C:\Game\Data\Pack01.pf" --folder C:\mod\Data
```

Options: `--names list.csv` (extra paths), `--overwrite`, `--no-unnamed`, `--all-versions`.

### File names

The `.hf` stores only a 32-bit hash per path: djb2 over the lower-case path, skipping `.`, `\` and `/`. To show the real name, the program needs to know the path, from one of these sources:

1. the header written before the file in the `.pf`, when it exists;
2. the built-in list `pack_studio/caminhos.txt`;
3. `nomes.txt` next to the executable, which grows with every pack you open.

Pull requests with more path lists are welcome.

### Build

```powershell
py -3 -m pip install -r requirements.txt
.\build.bat
```

The executable is written to `dist\JvTx-ToolDescriptAll.exe`.

### Notes

- Extraction copies the bytes exactly as stored. Some packs keep certain tables encrypted or compressed, and those files are extracted as stored.
- Repacking appends data to the end of the `.pf`, without deleting old data, and only works with packs that have a `.hf` index.

---

## Português (BR)

Extrator universal de packs `.hf` / `.pf`, com interface gráfica e linha de comando.

- Abre **Pack01** e **Pack03**. **Abrir pasta Data** carrega os dois de uma vez.
- Detecta o formato sozinho: lê o **índice `.hf`** ou faz a **varredura do `.pf`**.
- Recupera nomes pelo hash, usando a lista embutida e o seu `nomes.txt`, que cresce a cada pack aberto.
- Busca, filtros, seleção múltipla, **Extrair tudo**, **Extrair selecionados** e **Reempacotar pasta**. O reempacotamento cria um backup `.hf.bak`.
- Arquivos sem nome conhecido saem como `Data\__sem_nome__\HASH.ext`.

Baixe o `JvTx-ToolDescriptAll.exe` em **Releases**. Os comandos da linha de comando estão na seção em inglês acima.

## Español

Extractor universal de packs `.hf` / `.pf`, con interfaz gráfica y línea de comandos. Abre Pack01 y Pack03, detecta el formato automáticamente, recupera nombres por hash y permite extraer, filtrar y reempaquetar. Descarga `JvTx-ToolDescriptAll.exe` en **Releases**.

## 한국어

`.hf` / `.pf` 팩용 범용 추출기입니다 (GUI 및 명령줄). Pack01과 Pack03을 열고, 형식을 자동으로 감지하며, 해시로 파일 이름을 복원하고, 추출·필터·리팩을 지원합니다. **Releases**에서 `JvTx-ToolDescriptAll.exe`를 내려받으세요.

## License

MIT © JvTx — see [LICENSE](LICENSE).
