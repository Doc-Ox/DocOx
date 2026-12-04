# DocOx

**The document doctor.** Remove hidden traces from your files. Works fully offline.

DocOx checks your documents for hidden information, such as author names, editing details, and invisible characters, then saves a clean copy. Your original file is never changed.

!<img width="256" height="256" alt="docox_logo" src="https://github.com/user-attachments/assets/dbb5befb-e727-4577-85ef-d63d006cc2e9" />


## Features

- **Metadata removal:** author, last editor, company, manager, keywords, comment authors, and hidden PDF info fields.
- **Invisible character removal:** zero-width spaces and similar characters in Word, Excel, PowerPoint, and text files.
- **Preview first:** choose a view to highlight special spaces, non-keyboard characters, or unique codes before saving.
- **Two fix modes:**
  - *Fix ONLY invisible characters* removes invisible characters and nothing else.
  - *Fix ALL unicode characters* also removes control codes, converts unusual spaces to normal spaces, and removes metadata.
- **Supported files:** Office and OpenDocument files (docx, xlsx, pptx, odt, and so on), PDF, and plain text.

## Download and install

1. Go to the [**Releases**](../../releases) page of this repository.
2. Under the latest version, download **DocOx.exe**.
3. Save it anywhere on your computer, for example in `Documents\DocOx`.
4. Double-click **DocOx.exe** to open it.

No Python, internet connection, or account is needed.

### If Windows shows a warning

Windows SmartScreen may say *"Windows protected your PC"* the first time you open a new app. This happens because DocOx is not signed with a paid certificate. To continue:

1. Click **More info**.
2. Click **Run anyway**.

Only do this for files you downloaded from this repository's Releases page.

### Antivirus

Some antivirus programs flag new `.exe` files built with PyInstaller as false positives. If that happens, use the "run from source" method below instead.

## How to use

1. Enter your name and choose a title, then click **OK**.
2. Click **Browse…** next to *Input file* and choose a document. Choose **Browse…** next to *Save as* if you want a different name or folder.
3. Pick a view in the *Preview view* slider to see what will be changed.
4. Click **Fix ONLY invisible characters** or **Fix ALL unicode characters**.
5. Open the saved copy and check it before sending.

## Run from source (optional)

You need Python 3.9 or newer.

```
python -m pip install pypdf pyinstaller
python docox.py
```

To build your own `DocOx.exe`:

```
python -m PyInstaller --onefile --windowed --name DocOx --icon docox_logo.ico --add-data "docox_logo.png;." --add-data "docox_logo_64.png;." --collect-all pypdf docox.py
```

The exe appears in the `dist` folder.

## Privacy

- DocOx runs entirely on your computer.
- It does not connect to the internet.
- It does not collect, send, or store your files or any usage data.

## Acceptable use

DocOx is made to protect privacy, such as removing an old author name before you share a file publicly or stripping hidden data from a template. It is not made to hide where a document came from in situations where that matters. Please follow the rules of your school, workplace, publisher, or client. If your institution requires disclosure of AI assistance, DocOx does not change that obligation. DocOx does not rewrite or disguise the content of your writing.

## Known limits

- Invisible characters are not removed from PDF files.
- Password-protected PDFs and scanned PDFs may not be cleanable. DocOx will tell you.
- Text, formatting, comment content, and images are not modified.

## Support and links

- Donate: https://sociabuzz.com/docox
- GitHub: https://github.com/Doc-Ox

## License

Free to use, copy, and share for personal and non-commercial purposes.

---

**Remember: be creative, be mindful, use DocOx.**

Love yourself, because DocOx loves you too. ❤️
