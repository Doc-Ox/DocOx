# How to use DocOx

This guide explains how to get DocOx and every feature in the app, step by step.

---

## 1. Download DocOx

DocOx is distributed as a single file: **DocOx.exe**.

1. Open the DocOx Releases page: https://github.com/Doc-Ox/DocOx/releases
2. Under the newest version, click **DocOx.exe** to download it.
3. Save it somewhere easy to find, for example `Documents\DocOx`.
4. Double-click **DocOx.exe** to open the app.

You do not need to install anything, and you do not need Python or an internet connection to use the app.

**Tip:** You can also open the Releases page from inside the app. Go to **File → Check Update**.

### If Windows shows "Windows protected your PC"

This appears the first time you open a new app that is not signed with a paid certificate. To continue:

1. Click **More info**.
2. Click **Run anyway**.

Only do this for files you downloaded from the official DocOx Releases page.

### If your antivirus blocks DocOx.exe

Some antivirus programs flag new apps built with Python as false positives. You can:
- Add an exception for `DocOx.exe` in your antivirus settings, or
- Run the source file instead: install Python 3.9 or newer, then run `python docox.py` in Command Prompt from the folder that contains `docox.py`.

---

## 2. Welcome screen

1. The logo bounces in and the text **Welcome Families!** appears.
2. Type your name in **Name**.
3. Choose a title in **Title**:
   - **Mr.** or **Mrs.**: adds the title before your name.
   - **Specify**: a new box appears where you type your own title, such as "Dr." or "Prof.".
   - **None**: uses only your name.
4. Click **OK** or press **Enter**.

The logo moves to the top-left corner and the main screen opens. Your name is only kept while the app is open. Nothing is saved to disk.

**Theme switch:** The sun and moon switch in the top-right corner of the welcome screen changes between light and dark mode.

---

## 3. Top bar

The top bar is always visible on the main screen.

| Menu | Item | What it does |
|---|---|---|
| File | **Home** | Fades back to the welcome screen |
| File | **Check Update** | Opens the DocOx Releases page in your browser |
| File | **Exit** | Closes DocOx |
| Help | **About DocOx** | Shows the about page with description, version, Donate, and GitHub |
| Help | **GitHub** | Opens the DocOx GitHub page in your browser |

**Theme switch (sun and moon):** Click it to switch between light and dark mode. The choice applies to the whole app and stays until you change it again.

---

## 4. Choose files

### Input file
The document you want to clean. Either:
- Click **Browse…** and pick a file, or
- Paste the full path and press **Enter**.

DocOx supports Word (.docx), Excel (.xlsx), PowerPoint (.pptx), OpenDocument files, PDF, and plain text files.

### Save as
Where the clean copy will be saved. When you pick an input file, DocOx fills this in automatically with a name ending in `_clean`, for example `report_clean.docx`. Click **Browse…** to change the name or folder.

**The original file is never changed.**

---

## 5. Preview options

Below the file boxes are four switches. You can turn on any combination at the same time.

### Remove metadata
Lists the hidden information stored in the file. This includes:
- Author and last editor
- Company and manager
- Keywords, description, and category
- Comment and revision authors
- Custom properties (Office files)
- Title, subject, creator, and producer (PDF files)

Metadata is shown at the top of the preview.

### Show spaces
Highlights unusual spaces, such as non-breaking spaces and wide spaces. They appear with a **green** highlight and a dot (·) in place of the space.

### Show non-keyboard
Highlights every character that is not on a standard keyboard, such as accented letters, symbols, and characters from other languages. These appear with a **pink** highlight.

Note: this is an information view. Letters from other languages are not removed by either fix button.

### Show unique code
Highlights invisible and control characters. They appear with an **orange** highlight and a code such as `[U+200B]`. The code shows the exact Unicode character, so you can tell what it is.

**Tip:** Turn on all four switches if you want the full picture.

---

## 6. Fix buttons

Click one of these after checking the preview.

### Fix ONLY invisible characters
Removes only invisible characters, such as zero-width spaces and bidirectional control marks. Everything else stays the same, including metadata and special spaces.

Use this when you only want to remove hidden characters that can break text search or copy and paste.

### Fix ALL unicode characters
Does everything the first button does, and also:
- Removes control codes
- Converts unusual spaces (non-breaking, em space, ideographic space) into normal spaces
- Removes metadata such as author, company, and comment authors

Letters from other languages and symbols are kept. Deleting them would destroy the document.

After a fix, the result appears in the preview area. It lists how many items were removed and where the saved copy is.

---

## 7. Step-by-step example

1. Download and open **DocOx.exe**, then enter your name and click **OK**.
2. Click **Browse…** next to *Input file* and choose `report.docx`.
3. The *Save as* box fills with `report_clean.docx`.
4. Turn on **Remove metadata** and **Show unique code**.
5. Check the preview. Review the author name and the orange highlights.
6. Click **Fix ALL unicode characters**.
7. Open `report_clean.docx` and check it before sending.

---

## 8. Good to know

- **Always check the clean copy** before you share it.
- **Test on a copy first** if the file is important.
- **PDF files**: invisible characters are not changed. Password-protected and scanned PDFs may not be cleanable, and DocOx will tell you.
- **Text, formatting, comments, and images** are not modified.
- **Window size**: you can resize or maximize the window. The layout adjusts to fit.
- **Keep DocOx.exe in a folder you control.** It does not need to be installed, so you can also run it from a USB drive.

---

## 9. Troubleshooting

| Problem | What to do |
|---|---|
| "This file cannot be cleaned" | The file type is not supported, or it is protected by a password. Try saving a copy in a different format. |
| Preview shows "None found" | The file has no metadata or hidden characters, or the preview is not showing them. Turn on all four switches to check. |
| Font looks different from the screenshots | Install the free **Nunito** font from Google Fonts. DocOx uses it automatically when it is installed. |
| "Windows protected