

<div align="center">

<img src="https://github.com/user-attachments/assets/dbb5befb-e727-4577-85ef-d63d006cc2e9" alt="DocOx logo" width="400" />

# DocOx

**English** · [Bahasa Indonesia](README.id.md)

**The document doctor.** Remove hidden traces from your files. Works fully offline.

![Version](https://img.shields.io/badge/version-v0.4.0--beta.3-99AFD7?style=flat-square)
![Status](https://img.shields.io/badge/status-beta-99AFD7?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-99AFD7?style=flat-square)
![Platform](https://img.shields.io/badge/platform-Windows-99AFD7?style=flat-square)
![Offline](https://img.shields.io/badge/works-offline-99AFD7?style=flat-square)

[**Download**](https://github.com/Doc-Ox/DocOx/releases) · [How to use](HOW_TO_USE.md) · [Changelog](CHANGELOG.md) · [Donate ♥](https://sociabuzz.com/docox)

</div>

---

## ✨ What DocOx does

DocOx checks your documents for hidden information such as author names, editing details, and invisible characters. Then it saves a **clean copy**. Your original file is never changed.

| | Feature | Description |
|---|---|---|
| 🧹 | **Metadata removal** | Author, last editor, company, manager, comment authors, and PDF info fields |
| 🔍 | **Invisible character removal** | Zero-width spaces and similar characters that can break search and copy-paste |
| 👁️ | **Preview first** | See exactly what will change before anything is saved |
| 🎨 | **Highlights** | 🟢 spaces · 🟠 unique codes · 🩷 non-keyboard characters |
| 🌗 | **Light and dark mode** | Switch with the sun and moon toggle |
| 🔒 | **Fully offline** | No account, no internet, no data collected |

## 📄 Supported files

- **Office and OpenDocument:** `.docx`, `.xlsx`, `.pptx`, `.odt`, and more
- **PDF:** metadata removal (password-protected and scanned PDFs may not be cleanable)
- **Plain text:** `.txt`, `.md`, `.csv`, and similar

## ⬇️ Download and run

1. Go to the [**Releases**](https://github.com/Doc-Ox/DocOx/releases) page.
2. Download **DocOx.exe** from the newest version.
3. Double-click it. No installation, Python, or internet connection is needed.

> **"Windows protected your PC"?** Click **More info**, then **Run anyway**. This appears because DocOx is not signed with a paid certificate. Only do this for files downloaded from this page.

## 🚀 Quick start

1. Enter your name and choose a title, then click **OK**.
2. Click **Browse…** next to *Input file* and pick a document.
3. Turn on the preview switches to see what will change.
4. Click **Fix ONLY invisible characters** or **Fix ALL unicode characters**.
5. Open the clean copy and check it before sharing.

For a full guide to every feature, see [**HOW_TO_USE.md**](HOW_TO_USE.md).

## 🛠️ Run from source

Requires Python 3.9 or newer.

```bash
python -m pip install pypdf pyinstaller
python docox.py
```

To build your own `DocOx.exe`:

```bash
python -m PyInstaller --onefile --windowed --name DocOx --icon icon/docox_logo.ico --add-data "icon/docox_logo.png;icon" --add-data "icon/docox_logo_64.png;icon" --collect-all pypdf docox.py
```

The exe appears in the `dist` folder.

## ⚠️ Known limits

- Invisible characters are not removed from PDF files.
- Text, formatting, comments, and images are not modified.
- Some antivirus tools flag new `.exe` builds as false positives.

## 🔐 Privacy

DocOx runs entirely on your computer. It does not connect to the internet, collect data, or store your files.

## 🤍 Support

If DocOx helps you, you can support its development:

- ♥ Donate: https://sociabuzz.com/docox
- 🐙 GitHub: https://github.com/Doc-Ox

## 📜 License

Released under the [MIT License](LICENSE). Free to use, copy, modify, and share.

## ⚖️ Acceptable use

DocOx is made to protect privacy, such as removing an old author name before sharing a file publicly or stripping hidden data from a template. It is not made to hide where a document came from when that matters. Follow the rules of your school, workplace, publisher, or client. If your institution requires disclosure of AI assistance, DocOx does not change that obligation. DocOx does not rewrite or disguise the content of your writing.

## ⬇️ Download DocOx

| Version | File | Link |
|---|---|---|
| v0.4.0-beta.4 | DocOx.exe | [**Download DocOx.exe**](https://github.com/Doc-Ox/DocOx/releases/download/v0.4.0-beta.4/DocOx.exe) |
| v0.4.0-beta.3 | DocOx.exe | [**Download DocOx.exe**](https://github.com/Doc-Ox/DocOx/releases/download/v0.4.0-beta.3/DocOx.exe) |

All versions are available on the [**Releases**](https://github.com/Doc-Ox/DocOx/releases) page.

---

<div align="center">

**Remember: be creative, be mindful, use DocOx.**

Love yourself, because DocOx loves you too. ❤️

</div>
