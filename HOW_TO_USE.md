**[English](#english)** · **[Bahasa Indonesia](#bahasa-indonesia)**

---

# English

This guide explains how to get DocOx and how to use every feature, step by step.

## 1. Download DocOx

DocOx is distributed as one file: **DocOx.exe**.

1. Open the Releases page: https://github.com/Doc-Ox/DocOx/releases
2. Under the newest version, click **DocOx.exe** to download it.
3. Save it somewhere easy to find, for example `Documents\DocOx`.
4. Double-click **DocOx.exe** to open the app.

No installation, Python, or internet connection is needed.

**Tip:** You can open the Releases page from inside the app with **File → Check Update**.

### If Windows shows "Windows protected your PC"

This appears the first time you open an app that is not signed with a paid certificate.

1. Click **More info**.
2. Click **Run anyway**.

Only do this for files downloaded from the official DocOx Releases page.

### If your antivirus blocks DocOx.exe

Some antivirus programs flag new apps built with Python as false positives. You can:
- Add an exception for `DocOx.exe` in your antivirus settings, or
- Run the source file instead: install Python 3.9 or newer, then run `python docox.py` in Command Prompt from the folder that contains `docox.py`.

## 2. Welcome screen

1. The logo bounces in and the text **Welcome Families!** appears.
2. Type your name in **Name**.
3. Choose a title in **Title**:
   - **Mr.** or **Mrs.** adds the title before your name.
   - **Specify** opens a box where you type your own title, such as "Dr." or "Prof.".
   - **None** uses only your name.
4. Click **OK** or press **Enter**.

The logo moves to the top-left corner and the main screen opens. Your name is kept only while the app is open. Nothing is saved to disk.

**Theme switch:** The sun and moon switch in the top-right corner of the welcome screen changes between light and dark mode.

## 3. Top bar

The top bar is visible on the main screen.

| Menu | Item | What it does |
|---|---|---|
| File | **Home** | Fades back to the welcome screen |
| File | **Check Update** | Opens the Releases page in your browser |
| File | **Exit** | Closes DocOx |
| Help | **About DocOx** | Shows the description, version, Donate, and GitHub buttons |
| Help | **GitHub** | Opens the DocOx GitHub page in your browser |

**Theme switch (sun and moon):** Click it to change between light and dark mode. The choice applies to the whole app.

## 4. Choose files

### Input file
The document you want to clean. Either:
- Click **Browse…** and pick a file, or
- Paste the full path and press **Enter**.

Supported: Word (.docx), Excel (.xlsx), PowerPoint (.pptx), OpenDocument files, PDF, and plain text.

### Save as
Where the clean copy is saved. When you pick an input file, DocOx fills this in with a name ending in `_clean`, for example `report_clean.docx`. Click **Browse…** to change the name or folder.

**The original file is never changed.**

## 5. Preview switches

Four switches sit below the file boxes. You can turn on any combination at the same time.

### Remove metadata
Lists the hidden information stored in the file, shown at the top of the preview:
- Author and last editor
- Company and manager
- Keywords, description, and category
- Comment and revision authors
- Custom properties (Office files)
- Title, subject, creator, and producer (PDF files)

### Show spaces
Highlights unusual spaces, such as non-breaking and wide spaces, in **green**. Each one shows as a dot (·).

### Show non-keyboard
Highlights every character that is not on a standard keyboard, such as accented letters, symbols, and characters from other languages, in **pink**.

This is an information view. Neither fix button removes these characters.

### Show unique code
Highlights invisible and control characters in **orange**. Each one shows its code, such as `[U+200B]`, so you can see exactly which character it is.

**Tip:** Turn on all four switches for the full picture.

## 6. Fix buttons

Click one of these after you check the preview.

### Fix ONLY invisible characters
Removes only invisible characters, such as zero-width spaces and bidirectional control marks. Everything else stays the same, including metadata and special spaces.

Use this when you only need to remove hidden characters that break text search or copy-paste.

### Fix ALL unicode characters
Does everything the first button does, and also:
- Removes control codes
- Converts unusual spaces (non-breaking, em space, ideographic space) into normal spaces
- Removes metadata such as author, company, and comment authors

Letters from other languages and symbols are kept. Deleting them would damage the document.

After a fix, the preview area shows how many items were removed and where the clean copy was saved.

## 7. Step-by-step example

1. Open **DocOx.exe**, enter your name, and click **OK**.
2. Click **Browse…** next to *Input file* and choose `report.docx`.
3. The *Save as* box fills with `report_clean.docx`.
4. Turn on **Remove metadata** and **Show unique code**.
5. Check the preview. Review the author name and the orange highlights.
6. Click **Fix ALL unicode characters**.
7. Open `report_clean.docx` and check it before you share it.

## 8. Good to know

- **Always check the clean copy** before sharing it.
- **Test on a copy first** if the file is important.
- **PDF files:** invisible characters are not changed. Password-protected and scanned PDFs may not be cleanable, and DocOx will tell you.
- **Text, formatting, comments, and images** are not modified.
- **Window size:** you can resize or maximize the window. The layout adjusts.
- **Portable:** DocOx.exe does not need installing, so you can run it from a USB drive.

## 9. Troubleshooting

| Problem | What to do |
|---|---|
| "This file cannot be cleaned" | The file type is not supported, or it is protected by a password. Try a copy in a different format. |
| Preview shows "None found" | The file has no metadata or hidden characters. Turn on all four switches to check. |
| Font looks different from the screenshots | Install the free **Nunito** font from Google Fonts. DocOx uses it automatically when it is installed. |
| "Windows protected your PC" | Click **More info**, then **Run anyway**. See section 1. |
| Antivirus blocks DocOx.exe | This is a common false alarm for new apps. See section 1. |

## 10. Privacy

DocOx runs entirely on your computer. It does not connect to the internet, collect data, or store your files.

---

# Bahasa Indonesia

Panduan ini menjelaskan cara mendapatkan DocOx dan cara memakai setiap fitur, langkah demi langkah.

## 1. Unduh DocOx

DocOx dibagikan sebagai satu file: **DocOx.exe**.

1. Buka halaman Releases: https://github.com/Doc-Ox/DocOx/releases
2. Di bawah versi terbaru, klik **DocOx.exe** untuk mengunduhnya.
3. Simpan di tempat yang mudah dicari, misalnya `Documents\DocOx`.
4. Klik dua kali **DocOx.exe** untuk membuka aplikasi.

Tidak perlu instalasi, Python, atau koneksi internet.

**Tips:** Kamu bisa membuka halaman Releases dari dalam aplikasi lewat **File → Check Update**.

### Jika Windows menampilkan "Windows protected your PC"

Ini muncul saat pertama kali membuka aplikasi yang belum memiliki sertifikat berbayar.

1. Klik **More info**.
2. Klik **Run anyway**.

Lakukan ini hanya untuk file yang diunduh dari halaman Releases resmi DocOx.

### Jika antivirus memblokir DocOx.exe

Beberapa antivirus menandai aplikasi baru yang dibuat dengan Python sebagai false positive. Kamu bisa:
- Menambahkan pengecualian untuk `DocOx.exe` di pengaturan antivirus, atau
- Menjalankan source code-nya: pasang Python 3.9 atau lebih baru, lalu jalankan `python docox.py` di Command Prompt dari folder yang berisi `docox.py`.

## 2. Layar selamat datang

1. Logo akan muncul dengan efek memantul dan teks **Welcome Families!** tampil.
2. Ketik nama kamu di **Name**.
3. Pilih gelar di **Title**:
   - **Mr.** atau **Mrs.** menambahkan gelar sebelum nama kamu.
   - **Specify** membuka kotak untuk mengetik gelar sendiri, misalnya "Dr." atau "Prof.".
   - **None** hanya memakai nama kamu.
4. Klik **OK** atau tekan **Enter**.

Logo akan pindah ke pojok kiri atas dan layar utama terbuka. Nama kamu hanya disimpan selama aplikasi terbuka. Tidak ada yang disimpan ke disk.

**Tombol tema:** Tombol matahari dan bulan di pojok kanan atas layar selamat datang untuk mengganti mode terang dan gelap.

## 3. Bilah atas

Bilah atas terlihat di layar utama.

| Menu | Item | Fungsi |
|---|---|---|
| File | **Home** | Kembali ke layar selamat datang dengan transisi memudar |
| File | **Check Update** | Membuka halaman Releases di browser |
| File | **Exit** | Menutup DocOx |
| Help | **About DocOx** | Menampilkan deskripsi, versi, tombol Donasi, dan GitHub |
| Help | **GitHub** | Membuka halaman GitHub DocOx di browser |

**Tombol tema (matahari dan bulan):** Klik untuk berganti antara mode terang dan gelap. Pilihan ini
