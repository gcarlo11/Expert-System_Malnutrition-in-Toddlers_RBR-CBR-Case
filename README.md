# Sistem Pakar Gizi Buruk Balita (RBR dan CBR)

Proyek ini mengimplementasikan dua metode sistem pakar berbasis laporan:

- Rule Based Reasoning (RBR)
- Case Based Reasoning (CBR)

Aplikasi dibuat menggunakan Streamlit dan dipisah menjadi dua program agar setiap metode dapat diuji secara mandiri.

## Isi Proyek

- rbr_app.py: Aplikasi Streamlit untuk metode RBR
- cbr_app.py: Aplikasi Streamlit untuk metode CBR
- requirements.txt: Daftar dependensi Python
- Kelompok 5 Sistem Pakar_Contoh Kasus CBR dan RBR.md: Dokumen sumber data

## Ringkasan Metode

### 1) RBR (Rule Based Reasoning) + Forward Chaining

RBR menggunakan rule IF-THEN yang diambil dari tabel rules pada laporan:

- R1 -> JP01 (Kwashiorkor)
- R2 -> JP02 (Marasmus)
- R3 -> JP03 (Skorbut)
- R4 -> JP04 (Anemia)

Logika pada aplikasi:

- Fakta awal diisi dari gejala yang dijawab Ya.
- Forward chaining dijalankan untuk membentuk fakta kandidat penyakit dari gejala yang aktif.
- Rule utama R1-R4 akan fired jika semua gejala prasyarat terpenuhi.
- Jika tidak ada rule utama yang fired, sistem memberi rekomendasi berdasarkan dukungan gejala tertinggi:
  - similarity = jumlah gejala overlap / jumlah gejala pada rule
- Aplikasi menampilkan jejak inferensi (trace) forward chaining.

### 2) CBR (Case Based Reasoning) + Forward Chaining

CBR membandingkan kasus baru dengan basis kasus penyakit menggunakan bobot gejala dari laporan.

Forward chaining digunakan pada tahap retrieve kandidat:

- Fakta awal: gejala input dari jawaban Ya.
- Rule retrieve: gejala aktif memicu fakta kandidat penyakit.
- Hanya kandidat yang teraktivasi dihitung weighted similarity-nya.
- Aplikasi menampilkan jejak inferensi (trace) forward chaining.

Rumus similarity berbobot:

similarity = (jumlah bobot gejala penyakit yang cocok dengan kasus baru) / (total bobot gejala penyakit)

Program menampilkan:

- Nilai numerator, denominator, similarity
- Gejala yang cocok
- Rekomendasi diagnosis dengan nilai similarity tertinggi

## Persiapan Lingkungan

1. Pastikan Python 3.10+ sudah terpasang.
2. Masuk ke folder proyek.
3. Install dependensi:

pip install -r requirements.txt

## Menjalankan Aplikasi

Jalankan salah satu perintah berikut di terminal:

- Untuk RBR:

streamlit run rbr_app.py

- Untuk CBR:

streamlit run cbr_app.py

Setelah itu, browser akan membuka halaman Streamlit secara otomatis.

## Contoh Uji (KB01 dari Laporan)

Gejala KB01:

- GP01, GP02, GP03, GP06, GP07, GP12, GP16, GP17, GP18

Hasil CBR yang diharapkan:

- JP01 (Kwashiorkor): 50.00%
- JP03 (Skorbut): 46.15%
- JP04 (Anemia): 39.29%
- JP02 (Marasmus): 27.78%

Hasil RBR:

- Tidak ada exact subset match untuk seluruh gejala KB01
- Similarity tertinggi mengarah ke JP01 sekitar 62.5% (dibulatkan 63% sesuai laporan)

## Catatan

- Menjalankan file Streamlit dengan python nama_file.py akan mengeksekusi script, tetapi antarmuka web tidak berjalan sebagaimana mode Streamlit.
- Gunakan streamlit run nama_file.py agar UI tampil di browser.