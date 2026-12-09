<div align="center">

<img src="assets/icon.png" width="128" alt="ToolDescriptAll icon">

# JvTx - ToolDescriptAll

**Universal `.hf` / `.pf` pack extractor & repacker**

Open **Pack01** and **Pack03** from any client, browse them by category, and extract exactly what you need.

[![Download](https://img.shields.io/github/v/release/jaoteixeira/JvTx-ToolDescriptAll?label=Download&style=for-the-badge&color=7cc4ff)](https://github.com/jaoteixeira/JvTx-ToolDescriptAll/releases/latest)
[![Windows](https://img.shields.io/badge/Windows-10%20%7C%2011-b28cff?style=for-the-badge)](#-troubleshooting--faq)
[![License](https://img.shields.io/badge/License-MIT-9be7c4?style=for-the-badge)](LICENSE)
[![Discord](https://img.shields.io/badge/Discord-Join-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/47pVWP7Tr)

English · Português · Español · 한국어 *(interface languages)*

</div>

---

## 📑 Contents

1. [Why ToolDescriptAll](#-why-tooldescriptall)
2. [Quick start (60 seconds)](#-quick-start-60-seconds)
3. [Step-by-step tutorial](#-step-by-step-tutorial)
4. [Real-world scenarios](#-real-world-scenarios)
5. [Command line](#%EF%B8%8F-command-line)
6. [How file names work](#%EF%B8%8F-how-file-names-work)
7. [Troubleshooting & FAQ](#%EF%B8%8F-troubleshooting--faq)
8. [How it works (technical)](#%EF%B8%8F-how-it-works-technical)
9. [Build from source](#-build-from-source)
10. [License & credits](#-license--credits)

---

## ✨ Why ToolDescriptAll

| | |
|---|---|
| 🔍 **Format auto-detection** | Reads the `.hf` index, or scans the `.pf` directly when the index is missing or unreadable. |
| 📂 **Pack01 + Pack03 together** | Point it at the client's `Data` folder and both packs load at once. |
| 🗂️ **Category tabs** | Digimon, Map, Effect, Interface, NPC, Tamer, Quest… built from the pack's own folders. |
| ☑️ **Real multi-select** | Click, Shift+click ranges, Select all, Ctrl+A, search and filters. |
| 🏷️ **Name recovery** | ~56k known paths built in, and it learns new names from every pack you open. |
| ⤒ **Repack** | Put edited files back into the pack, with an automatic `.hf.bak` backup. |
| 🌐 **4 languages** | English, Português, Español, 한국어. |
| ⌨️ **CLI included** | The same executable works from the command line for scripts. |

> [!WARNING]
> **Antivirus / SmartScreen false positive.** The `.exe` is not code-signed (that requires a paid certificate), so some antivirus programs and Windows SmartScreen may flag it. This is common with PyInstaller apps. The full source is in this repository: review it or [build it yourself](#-build-from-source). On *"Windows protected your PC"*, click **More info → Run anyway**.

---

## ⚡ Quick start (60 seconds)

1. **Download** `JvTx-ToolDescriptAll.exe` from [Releases](https://github.com/jaoteixeira/JvTx-ToolDescriptAll/releases/latest).
2. **Run it.** No installation needed.
3. Click **Open Data folder** → select your game's `Data` folder.
4. Choose a **Destination** folder.
5. Click **Extract whole pack**. Done ✅

---

## 📖 Step-by-step tutorial

### Step 1 — Find your client's `Data` folder

The `Data` folder inside the game's install directory holds the packs. Each pack is a **pair** of files:

```text
C:\Games\MyClient\
└── Data\
    ├── Pack01.hf   ← index (hashes, sizes, positions)
    ├── Pack01.pf   ← the actual file data (large)
    ├── Pack03.hf
    └── Pack03.pf
```

> [!TIP]
> Names are case-insensitive: `pack01.pf`, `PACK01.PF` and `Pack01.pf` all work.

### Step 2 — Open the tool and pick a language

Run `JvTx-ToolDescriptAll.exe`. On first launch a **7-step tutorial** appears; reopen it any time with the **?** button. Switch the language with **EN · PT · ES · KR** in the top bar.

### Step 3 — Load the packs

| Option | When to use |
|---|---|
| **Open Data folder** | The easy way. Finds `Pack01` and `Pack03` and loads both. |
| **Select** (on a pack card) | Load one specific `.hf` or `.pf` file, e.g. a pack copied somewhere else. |

While loading, the card shows progress. When it finishes, it displays:
- **Mode:** `.hf index` or `.pf scan`
- **File count** and **total size**
- **% named:** how many files have their real path recovered

### Step 4 — Browse by category

Click the **Pack01** or **Pack03** card to switch packs. Then use:

- **Tabs**: `All`, `Digimon`, `Map`, `Effect`, `Interface`, `Npc`, `Tamer`… plus `Unnamed` for files without a known path.
- **Search box**: filters as you type (e.g. `agumon`, `.dds`, `table`).
- **All / Named / Hash**: show everything, only named files, or only hash-named files.

### Step 5 — Select files

| Action | Result |
|---|---|
| Click a row | Mark / unmark it |
| **Shift + click** | Mark a range |
| **Select all** or **Ctrl + A** | Mark everything visible in the current tab |
| Header checkbox | Toggle the whole tab |
| **Clear** | Unmark everything |

The counter at the bottom shows how many files are selected.

### Step 6 — Choose the destination

In the **Destination** card, click **Change** and pick an output folder. The tool remembers it.
Default: `Documents\ToolDescriptAll`.

### Step 7 — Extract

| Button | What it does |
|---|---|
| **Extract selected** | Extracts only the marked files |
| **Extract whole pack** | Extracts every file in the current pack |
| ☐ **Overwrite existing files** | Replaces files already in the destination (off = skip them) |

Watch the progress bar and the **Activity** log. When it finishes, click **open folder**.

### Step 8 — Check the result

Files keep the original folder structure:

```text
Documents\ToolDescriptAll\
└── Data\
    ├── digimon\agumon\...
    ├── map\digitalworld\...
    ├── interface\icon\...
    └── __sem_nome__\        ← files whose name is still unknown (HASH.ext)
```

🎉 **That's it: Pack01 and Pack03 extracted.**

---

## 🎬 Real-world scenarios

<details open>
<summary><b>Scenario 1 — "I want everything from Pack01 and Pack03"</b></summary>

1. **Open Data folder** → `C:\Games\MyClient\Data`
2. Wait until both cards show their file count.
3. **Destination** → **Change** → `D:\Extracted`
4. Click the **Pack01** card → **Extract whole pack**.
5. When it's done, click the **Pack03** card → **Extract whole pack**.

**Result:** `D:\Extracted\Data\...` holds the full content of both packs.

> Pack01 is usually tens of GB with tens of thousands of files. Make sure the destination drive has enough free space.

</details>

<details>
<summary><b>Scenario 2 — "I only need one Digimon's model and textures"</b></summary>

1. Load the packs and select the **Pack01** card.
2. Open the **Digimon** tab.
3. Type the name in the search box, e.g. `vikemon`.
4. Press **Ctrl + A** to select all results.
5. **Extract selected**.

**Result:** `Data\digimon\vikemon\` with the `.nif` model, `.kf` animations and `.tga`/`.dds` textures.

</details>

<details>
<summary><b>Scenario 3 — "I want all the game tables (.bin)"</b></summary>

1. Select the pack that holds the tables (usually **Pack03**).
2. Search for `.bin`.
3. **Ctrl + A** → **Extract selected**.

Or from the command line:

```powershell
JvTx-ToolDescriptAll.exe extract --pf "C:\Games\MyClient\Data\Pack03.pf" --out D:\Tables --path "data\bin\*"
```

> [!NOTE]
> Some newer clients store certain `.bin` tables encrypted. The tool extracts them **byte-for-byte as stored** and does not decrypt them.

</details>

<details>
<summary><b>Scenario 4 — "Extract every UI icon"</b></summary>

1. **Pack01** → **Interface** tab.
2. Search `icon\`.
3. **Ctrl + A** → **Extract selected**.

**Result:** `Data\interface\icon\*.tga / *.bmp / *.dds`.

</details>

<details>
<summary><b>Scenario 5 — "Many files are named like 4C9E944D.nif"</b></summary>

Those files were extracted correctly, but their original path isn't known yet (see [How file names work](#%EF%B8%8F-how-file-names-work)).

1. Get a path list (`.txt` or `.csv`) with one `Data\...` path per line, e.g. from another client, a modding community, or the game's own config files.
2. Click **+ Name list** and choose the file.
3. The packs reload and every matching hash gets its real name.
4. Extract again.

New names are saved to `nomes.txt` next to the exe, so you only do this once.

</details>

<details>
<summary><b>Scenario 6 — "The .hf is missing, or the tool can't read it"</b></summary>

You don't need to do anything. When the index is missing or uses an unknown layout, ToolDescriptAll switches to **`.pf` scan** mode and finds every file by the header stored inside the `.pf`. The pack card shows **`.pf scan`**.

In scan mode the names come straight from the `.pf`, so packs read this way are usually **100% named**.

</details>

<details>
<summary><b>Scenario 7 — "I edited a texture and want to put it back"</b></summary>

1. Create a folder with the same structure as the pack, for example:
   ```text
   D:\MyMod\Data\interface\icon\sicon01.bmp
   ```
2. **Back up your client's `Data` folder** (recommended).
3. Select the target pack card → **Repack folder** → choose `D:\MyMod`.
4. Confirm.

The new data is appended to the `.pf` and the `.hf` index is updated. The first time, a `Pack0X.hf.bak` backup is created.

</details>

<details>
<summary><b>Scenario 8 — "Automate it in a script"</b></summary>

```powershell
$tool = "C:\Tools\JvTx-ToolDescriptAll.exe"
$data = "C:\Games\MyClient\Data"

& $tool list    --pf "$data\Pack01.pf" --csv pack01.csv          # inventory
& $tool extract --pf "$data\Pack01.pf" --out D:\out --no-unnamed  # named files only
& $tool extract --pf "$data\Pack03.pf" --out D:\out
```

</details>

---

## ⌨️ Command line

Run the exe **with arguments** to use the CLI; run it **without** arguments to open the interface.

```powershell
JvTx-ToolDescriptAll.exe info    --pf <pack.pf>                       # format, count, size, % named
JvTx-ToolDescriptAll.exe list    --pf <pack.pf> --csv <out.csv>       # export the file list
JvTx-ToolDescriptAll.exe extract --pf <pack.pf> --out <folder>        # extract
JvTx-ToolDescriptAll.exe repack  --pf <pack.pf> --folder <mod folder> # repack
```

| Option | Commands | Description |
|---|---|---|
| `--hf <file>` | all | Index file (default: same name as the `.pf`) |
| `--mode auto\|indice\|varredura` | all | Force `.hf` index or `.pf` scan (default `auto`) |
| `--names <file>` | all | Extra path list (repeatable) |
| `--all-versions` | all | In scan mode, keep older copies of repacked files |
| `--path <pattern>` | extract | Filter, e.g. `data\bin\table\*` (repeatable) |
| `--overwrite` | extract | Replace existing files |
| `--no-unnamed` | extract | Skip files without a known name |

---

## 🏷️ How file names work

The `.hf` index does **not** store file names, only a 32-bit hash of each path. To show `Data\digimon\agumon\agumon.nif` instead of `9F12A0C3.nif`, the tool needs to already know that path. It looks in:

1. **The `.pf` header** stored before each file, when the client writes one.
2. **The built-in list** (`pack_studio/caminhos.txt`, ~56k paths).
3. **`nomes.txt`** next to the exe, which grows with every pack and name list you load.

Unknown files are **still extracted completely**. They're saved as `Data\__sem_nome__\HASH.ext`, with the extension detected from the file's content (`nif`, `dds`, `tga`, `wav`, `ogg`, `png`…).

> 💡 Have a path list? Open a pull request or share it on [Discord](https://discord.gg/47pVWP7Tr) to improve coverage for everyone.

---

## 🛠️ Troubleshooting & FAQ

<details>
<summary><b>Windows says "Windows protected your PC"</b></summary>

Click **More info → Run anyway**. The exe isn't code-signed; see the warning at the top.
</details>

<details>
<summary><b>The window opens blank or doesn't open</b></summary>

Install the [Microsoft Edge WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/) (already included in Windows 11).
</details>

<details>
<summary><b>"Pack not found" when using Open Data folder</b></summary>

Make sure you selected the `Data` folder itself (the one that directly contains `Pack01.pf`), not the game's root folder. Or load each pack with **Select**.
</details>

<details>
<summary><b>Extraction fails with long paths</b></summary>

Choose a short destination like `D:\X`. Some map paths are very deep and can exceed Windows' 260-character limit.
</details>

<details>
<summary><b>Extracted .bin files look like random data</b></summary>

That pack stores those tables encrypted. The tool extracts them as stored and does not decrypt them.
</details>

<details>
<summary><b>Is it safe for my client?</b></summary>

Extraction is **read-only**: it never modifies the packs. Only **Repack** writes to them, and it backs up the `.hf` first.
</details>

---

## ⚙️ How it works (technical)

<details>
<summary>Show details</summary>

**`.hf` index**

```text
u32 version
u32 count
count × 24-byte entries:
  u32 flag   u32 size   u32 size   u32 hash   u64 offset
```

**`.pf` file header** (268 bytes, before each file's data)

```text
0x000  char[260]  path, XOR 0xD0
0x104  u32        flags
0x108  i32        path length
0x10C  ...        file data
```

**Path hash** (djb2 variant): lower-case the path, skip `.` `\` `/`, then `h = h * 33 + c` starting from `5381` (uint32).

**Detection:** if the `.hf` parses as a standard index, the tool uses **index** mode. Otherwise it **scans** the `.pf` header by header.

</details>

---

## 🧱 Build from source

Requires **Python 3.10+** on Windows.

```powershell
git clone https://github.com/jaoteixeira/JvTx-ToolDescriptAll.git
cd JvTx-ToolDescriptAll
py -3 -m pip install -r requirements.txt
.\build.bat
```

Output: `dist\JvTx-ToolDescriptAll.exe`. To run without building: `py -3 main.py`.

```text
main.py                  entry point (GUI without args, CLI with args)
pack_studio/core.py      pack reading, extraction, repack
pack_studio/gui.py       window and bridge to the interface
pack_studio/ui.html      interface
pack_studio/i18n.py      translations
pack_studio/caminhos.txt built-in path list
```

---

## 📜 License & credits

Released under the [MIT License](LICENSE).

<div align="center">

Made with ❤️ by **JvTx**

[![Discord](https://img.shields.io/badge/Join%20the%20community-Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/47pVWP7Tr)

</div>
