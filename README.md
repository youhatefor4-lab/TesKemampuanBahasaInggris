# Tes Kemampuan Bahasa Inggris
## Tujuan

Program ini dibuat sebagai sarana belajar mandiri dan eksplorasi sederhana dalam bidang pengolahan teks dan analisis soal bahasa Inggris. Secara pribadi, proyek ini juga berfungsi sebagai cara menyibukkan diri dengan kegiatan yang produktif, yaitu mempelajari cara kerja program komputer dalam membaca, mengelompokkan, dan menganalisis soal-soal bahasa Inggris secara otomatis.

Program akan membaca dokumen referensi dan dokumen soal, kemudian mencoba mengidentifikasi kategori setiap soal berdasarkan kata kunci yang ditemukan pada pertanyaan.

## Cara Instalasi

1. Pastikan Python 3 sudah terpasang pada komputer.

2. Buka Terminal.

3. Masuk ke folder proyek.

4. Aktifkan virtual environment (jika tersedia).

5. Instal seluruh kebutuhan program menggunakan perintah:

   pip install -r requirements.txt

6. Tunggu hingga seluruh proses instalasi selesai.

## Cara Menjalankan Program

1. Pastikan dokumen referensi dan dokumen soal berada pada folder `data`.

2. Pastikan nama file sesuai dengan yang digunakan pada program:

   * `data/teks_referensi.docx`
   * `data/soal.docx`

3. Buka Terminal pada folder proyek.

4. Jalankan program dengan perintah:

   python3 main.py

5. Program akan memproses dokumen dan menghasilkan file keluaran berupa JSON pada folder `output`.

## Format Dokumen yang Didukung

Saat ini program mendukung dokumen Microsoft Word dengan format:

* `.docx`

Format lama seperti:

* `.doc`

belum didukung secara langsung oleh parser yang digunakan.

Dokumen referensi berisi materi atau teks bacaan yang menjadi sumber soal.

Dokumen soal berisi daftar pertanyaan yang akan dianalisis dan diklasifikasikan berdasarkan kategori tertentu, misalnya:

* Main Idea
* Detail Information
* Vocabulary
* Moral Value
* Character Traits
* Prediction
* Supporting Details
* Cause and Effect
* Reading Comprehension - Objectiveness

## Hasil Keluaran

Hasil analisis disimpan dalam format JSON pada folder:

output/

Contoh nama file keluaran:

sample_output.json

File tersebut berisi daftar soal dan kategori yang berhasil dikenali oleh program.

## Build APK Android

Proyek dapat dibangun otomatis melalui GitHub Actions:

1. Push perubahan ke branch `main`.
2. Buka tab `Actions` pada repository GitHub.
3. Jalankan workflow `Build Android APK` atau tunggu build otomatis selesai.
4. Unduh APK dari bagian `Artifacts`.

APK yang dihasilkan mendukung arsitektur `arm64-v8a` dan `armeabi-v7a`.
