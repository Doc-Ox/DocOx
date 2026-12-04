<div align="center">

<img src="https://github.com/user-attachments/assets/dbb5befb-e727-4577-85ef-d63d006cc2e9" alt="DocOx logo" width="400" />

# DocOx

**[English](README.md)** · **Bahasa Indonesia**

**Dokter dokumen.** Hapus jejak tersembunyi dari file kamu. Berjalan sepenuhnya offline.

![Versi](https://img.shields.io/badge/versi-v0.4.0--beta.3-99AFD7?style=flat-square)
![Status](https://img.shields.io/badge/status-beta-99AFD7?style=flat-square)
![Lisensi](https://img.shields.io/badge/lisensi-MIT-99AFD7?style=flat-square)
![Platform](https://img.shields.io/badge/platform-Windows-99AFD7?style=flat-square)
![Offline](https://img.shields.io/badge/bekerja-offline-99AFD7?style=flat-square)

[**Unduh**](https://github.com/Doc-Ox/DocOx/releases) · [Cara pakai](HOW_TO_USE.md) · [Riwayat perubahan](CHANGELOG.md) · [Donasi ♥](https://sociabuzz.com/docox)

</div>

---

## ✨ Apa itu DocOx

DocOx memeriksa dokumen kamu untuk mencari informasi tersembunyi, seperti nama penulis, jejak pengeditan, dan karakter tak terlihat. Setelah itu, DocOx menyimpan **salinan bersih**. File asli kamu tidak pernah diubah.

| | Fitur | Keterangan |
|---|---|---|
| 🧹 | **Hapus metadata** | Penulis, pengedit terakhir, perusahaan, manajer, penulis komentar, dan info PDF |
| 🔍 | **Hapus karakter tak terlihat** | Spasi lebar-nol dan karakter sejenis yang bisa merusak pencarian dan copy-paste |
| 👁️ | **Pratinjau dulu** | Lihat dengan jelas apa yang akan berubah sebelum apa pun disimpan |
| 🎨 | **Sorotan** | 🟢 spasi · 🟠 kode unik · 🩷 karakter non-keyboard |
| 🌗 | **Mode terang dan gelap** | Ganti dengan tombol matahari dan bulan |
| 🔒 | **Sepenuhnya offline** | Tanpa akun, tanpa internet, tanpa pengumpulan data |

## 📄 File yang didukung

- **Office dan OpenDocument:** `.docx`, `.xlsx`, `.pptx`, `.odt`, dan lainnya
- **PDF:** penghapusan metadata (PDF yang diproteksi kata sandi atau hasil scan mungkin tidak bisa dibersihkan)
- **Teks biasa:** `.txt`, `.md`, `.csv`, dan sejenisnya

## ⬇️ Unduh dan jalankan

1. Buka halaman [**Releases**](https://github.com/Doc-Ox/DocOx/releases).
2. Unduh **DocOx.exe** dari versi terbaru.
3. Klik dua kali file tersebut. Tidak perlu instalasi, Python, atau koneksi internet.

> **"Windows protected your PC"?** Klik **More info**, lalu **Run anyway**. Ini muncul karena DocOx belum memiliki sertifikat berbayar. Lakukan ini hanya untuk file yang diunduh dari halaman ini.

## 🚀 Mulai cepat

1. Masukkan nama dan pilih gelar, lalu klik **OK**.
2. Klik **Browse…** di sebelah *Input file* dan pilih dokumen.
3. Aktifkan sakelar pratinjau untuk melihat apa yang akan berubah.
4. Klik **Fix ONLY invisible characters** atau **Fix ALL unicode characters**.
5. Buka salinan bersih dan periksa sebelum dibagikan.

Untuk panduan lengkap setiap fitur, lihat [**HOW_TO_USE.md**](HOW_TO_USE.md).

## 🛠️ Jalankan dari source code

Membutuhkan Python 3.9 atau lebih baru.

```bash
python -m pip install pypdf pyinstaller
python docox.py
```

Untuk membangun `DocOx.exe` sendiri:

```bash
python -m PyInstaller --onefile --windowed --name DocOx --icon icon/docox_logo.ico --add-data "icon/docox_logo.png;icon" --add-data "icon/docox_logo_64.png;icon" --collect-all pypdf docox.py
```

File exe akan muncul di folder `dist`.

## ⚠️ Batasan

- Karakter tak terlihat tidak dihapus dari file PDF.
- Teks, format, komentar, dan gambar tidak diubah.
- Beberapa antivirus menandai `.exe` baru sebagai false positive.

## 🔐 Privasi

DocOx berjalan sepenuhnya di komputer kamu. DocOx tidak terhubung ke internet, tidak mengumpulkan data, dan tidak menyimpan file kamu.

## 🤍 Dukung kami

Jika DocOx membantu kamu, kamu bisa mendukung pengembangannya:

- ♥ Donasi: https://sociabuzz.com/docox
- 🐙 GitHub: https://github.com/Doc-Ox

## 📜 Lisensi

Dirilis di bawah [Lisensi MIT](LICENSE). Bebas digunakan, disalin, diubah, dan dibagikan.

## ⚖️ Penggunaan yang bertanggung jawab

DocOx dibuat untuk melindungi privasi, misalnya menghapus nama penulis lama sebelum membagikan file ke publik, atau membersihkan data tersembunyi dari template. DocOx tidak dibuat untuk menyembunyikan asal dokumen ketika hal itu penting. Ikuti aturan sekolah, tempat kerja, penerbit, atau klien kamu. Jika institusi kamu mewajibkan pengungkapan penggunaan AI, DocOx tidak mengubah kewajiban itu. DocOx tidak menulis ulang atau menyamarkan isi tulisan kamu.

## ⬇️ Unduh DocOx

| Versi | File | Link |
|---|---|---|
| v0.4.0-beta.4 | DocOx.exe | [**Unduh DocOx.exe**](https://github.com/Doc-Ox/DocOx/releases/download/v0.4.0-beta.4/DocOx.exe) |
| v0.4.0-beta.3 | DocOx.exe | [**Unduh DocOx.exe**](https://github.com/Doc-Ox/DocOx/releases/download/v0.4.0-beta.3/DocOx.exe) |

Semua versi tersedia di halaman [**Releases**](https://github.com/Doc-Ox/DocOx/releases).

---

<div align="center">

**Ingat: jadilah kreatif, bijaksana, dan gunakan DocOx.**

Cintai dirimu sendiri, karena DocOx juga mencintaimu. ❤️

</div>
