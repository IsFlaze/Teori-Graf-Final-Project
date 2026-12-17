# Proyek Akhir Teori Graf

Repositori ini berisi dua program:

1. **Knight's Tour** — mencari rute kuda yang mengunjungi setiap kotak papan catur 8×8 tepat satu kali. Program mendukung *open tour* dan *closed tour*, lalu menampilkan serta menyimpan visualisasi rute.
2. **Longest Monotonically Increasing Subsequence (LMIS)** — mencari subsequence naik terpanjang dari suatu deret bilangan. Program mendukung aturan *strictly increasing* (`<`) dan *non-decreasing* (`<=`).

## Persiapan

Knight's Tour menggunakan Python dan Matplotlib. Pasang Matplotlib jika belum tersedia:

```bash
python -m pip install matplotlib
```

LMIS sudah disediakan sebagai executable `src/LMIS`. Jika ingin membangun ulang executable dari source, diperlukan compiler C++ seperti `g++`.

## Menjalankan Knight's Tour

Dari folder utama proyek:

```bash
python src/The-Knights-Tour.py
```

Masukkan kolom dan baris awal (1–8), lalu pilih `1` untuk *open tour* atau `2` untuk *closed tour*. Program menampilkan urutan kotak yang dikunjungi dan membuka visualisasi papan. Gambar disimpan sebagai `knights_tour_open.png` atau `knights_tour_closed.png` di folder kerja saat program dijalankan.

Pencarian rute menggunakan backtracking dengan kandidat langkah yang diurutkan memakai heuristik Warnsdorff.

### Alur penggunaan

1. Jalankan program, lalu masukkan kolom awal dan baris awal dengan angka 1–8. Contohnya, `1` lalu `1` untuk memulai dari kotak A1.
2. Pilih jenis rute: `1` untuk *open tour* (langkah terakhir tidak harus kembali ke awal) atau `2` untuk *closed tour* (langkah terakhir harus dapat kembali ke awal dengan satu gerakan kuda).
3. Jika rute ditemukan, program mencetak koordinat semua langkah, menampilkan papan dengan nomor urutan dan panah rute, lalu menyimpan gambar PNG di folder kerja. Jika tidak ditemukan, program menampilkan pesan bahwa rute tidak ditemukan.

Contoh potongan output teks:

```text
Rute ditemukan: 64 kotak dikunjungi.
Koordinat langkah (kolom, baris), indeks 1-8:
(1,1) -> (2,3) -> ...
Gambar rute disimpan ke: knights_tour_open.png
```

## Menjalankan LMIS

Jalankan executable dari folder utama proyek:

```bash
./src/LMIS
```

Jika executable belum tersedia atau source diubah, kompilasi ulang dengan:

```bash
g++ -std=c++17 -O2 src/Largest-Monotonically-Increasing-Subsequence.cpp -o src/LMIS
```

Pilih salah satu sumber deret: input manual, deret acak, atau data uji bawaan. Setelah itu, pilih mode kenaikan. Program menampilkan deret input, panjang subsequence, dan salah satu subsequence terpanjang yang ditemukan.

Algoritma LMIS menggunakan dynamic programming dengan kompleksitas waktu O(n²) dan memori O(n), untuk `n` elemen.

### Alur penggunaan

1. Pilih sumber data: `1` untuk mengetik deret bilangan bulat, `2` untuk membuat deret acak, atau `3` untuk memakai data uji bawaan.
2. Untuk input manual, ketik semua bilangan dalam satu baris dan pisahkan dengan spasi. Contoh: `4 1 13 7 0 2 8 11 3`.
3. Untuk deret acak, masukkan jumlah elemen, nilai minimum, lalu nilai maksimum.
4. Pilih mode: `s` untuk *strictly increasing* (`<`, pilihan selain `n` juga memakai mode ini), atau `n` untuk *non-decreasing* (`<=`).
5. Program mencetak deret input, mode yang dipilih, panjang subsequence terpanjang, dan salah satu subsequence yang memenuhi aturan tersebut.

Contoh hasil untuk data uji bawaan pada mode strict:

```text
Deret Input      : [ 4, 1, 13, 7, 0, 2, 8, 11, 3 ]
Mode             : Strictly Increasing (<)
Panjang LIS      : 4
Subsequence (LIS): [ 1, 2, 8, 11 ]
```
