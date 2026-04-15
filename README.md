# H1D024136-PraktikumKB-Pertemuan4


## Sekilas Tentang Program Ini

Program ini dibikin pakai **Python** dengan antarmuka grafis atau GUI dari **Tkinter**. Jadi, pas dijalankan, program bakal nanya beberapa pertanyaan soal gejala yang dialami komputermu, kayak "Apakah komputer sering restart sendiri?" atau "Apakah muncul Blue Screen?". Kamu tinggal jawab **YA** atau **TIDAK**. 

Nanti di akhir, program bakal mikir dan nampilin kemungkinan kerusakan yang dialami komputermu beserta persentase kecocokannya dan solusinya.

## Penjelasan Source Code (`tugas_pert4.py`)

Biar makin paham gimana kode program ini jalan, kita bedah pelan-pelan ya bagian-bagian kodenya:

### 1. Knowledge Base (Basis Pengetahuan)
Di bagian atas kode, ada variabel `database_kerusakan`. Ini ibarat otaknya si pakar yang nyimpen catatan penyakit (kerusakan) lengkap dengan gejala-gejalanya dan cara benerinnya.
Kita pakai struktur data **Dictionary** di Python biar rapi dan gampang diproses. Tiap kerusakan punya dua poin utama:
- `gejala`: Disimpan pakai *Set* `{...}` yang isinya kode gejala. Pakai *set* ini ngebantu banget biar gampang nyocokkin data nanti (tinggal cari irisannya).
- `solusi`: Teks saran perbaikan buat mengatasi kerusakan tersebut.

### 2. Daftar Semua Pertanyaan (Gejala)
Berikutnya ada variabel list `semua_gejala` yang isinya pasangan antara *kode gejala* dan *pertanyaan* yang bakal ditampilin di layar. Daftar ini jadi patokan program buat ngelempar pertanyaan satu per satu ke kamu berurutan.

### 3. Mesin Inferensi (Logika Nebak Kerusakan)
Ini bagian intinya, ada di dalam fungsi `diagnosa(gejala_user)`. 
Cara kerjanya pakai pendekatan **Forward Chaining**. Intinya, dia ngumpulin fakta (jawaban dari kamu) dulu, baru narik kesimpulannya.
- Program ngecek setiap data kerusakan yang ada di database.
- Terus nyari **irisan** antara gejala yang ada di database dengan gejala yang kamu jawab "YA". Nah ini keuntungannya kita pakai tipe data *Set* di awal, cari irisannya cukup pakai simbol `&`.
- Kalau ada gejala yang nyangkut/cocok, program bakal ngitung persentase kecocokannya dengan rumus: `(jumlah gejala cocok / total gejala di kerusakan tersebut) * 100`.
- Terakhir, hasilnya dimasukkan ke list dan langsung diurutin dari persentase kecocokan yang paling tinggi ke yang paling rendah.

### 4. Tampilan Antarmuka (GUI)
Bagian class `AplikasiPakarKomputer` ini murni buat ngurusin visual program pakai pustaka bawaan python, yaitu `tkinter`. Alurnya begini:
- Bikin jendela utama kotak biasa (ukuran 400x250).
- Nampilin teks sambutan dan tombol "Mulai Diagnosa".
- Pas tombol kamu klik, program bakal nampilin pertanyaan dan ganti tombolnya jadi "YA" dan "TIDAK". Ada variabel penghitung bernama `self.indeks_pertanyaan` buat ngelacak kita lagi ada di pertanyaan ke berapa.
- Setiap memencet "YA", kode gejalanya bakal dicatat dan dimasukkin ke dalam list `self.gejala_terpilih`.
- Terus program ngulangin nampilin pertanyaan ke layar sampai beres habis.
- Pas dipenghujung pertanyaan, program otomatis manggil fungsi `proses_hasil()` yang langsung ngoper jawaban kamu ke Mesin Inferensi (`diagnosa()`).
- Taraaa! Hasil akhirnya bakal ditongolin dalam bentuk kotak pesan *pop-up* (*messagebox*).

## Cara Menjalankan Program

```bash
python tugas_pert4.py
```

Terus tinggal klik-klik aja sesuai keadaan komputermu!
