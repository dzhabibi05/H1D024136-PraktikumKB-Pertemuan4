# H1D024136-PraktikumKB-Pertemuan4


## Analisis Source Code (`tugas_pert4.py`)

Berikut adalah penjabaran formal mengenai arsitektur kode sumber pada program ini:

### 1. Knowledge Base (Basis Pengetahuan)
Basis pengetahuan pada program direpresentasikan dalam variabel `database_kerusakan`. Struktur data yang digunakan adalah **Dictionary**, yang efisien untuk memetakan nama kerusakan berdasarkan data terkait. Konfigurasi setiap jenis kerusakan memuat dua entitas utama:
- `gejala`: Diklasifikasikan menggunakan tipe data *Set* (`{...}`). Implementasi himpunan *Set* ini krusial untuk memfasilitasi algoritma pencarian kecocokan elemen secara irisan (algoritma *intersection*).
- `solusi`: Berupa luaran untaian teks (String) yang merinci manual langkah perbaikan teknis berurutan untuk memperbaiki kerusakan.

### 2. Daftar Gejala Eksekusi
Variabel `semua_gejala` merupakan struktur data *List* yang memuat himpunan *Tuple* antara identitas *kode gejala* sistematis dan deskripsi string *pertanyaan luaran* yang dirender pada antarmuka aplikasi. Kumpulan data ini digunakan secara sekuensial bagi program untuk memunculkan antrian kuesioner.

### 3. Mesin Inferensi
Logika pengambilan keputusan dan penalaran ditangani oleh fungsi utama `diagnosa(gejala_user)`. 
Algoritma yang diadopsi adalah metode **Forward Chaining** (Penalaran berbasis konklusi fakta maju). Alur pemrosesannya berjalan sebagai berikut:
- Mesin memeriksa keseluruhan *database* daftar kerusakan pada aplikasi.
- Proses kalkulasi menerapkan operator *intersection* / irisan himpunan (menggunakan simbol sintaks `&` pada tipe *Set*) antara kumpulan data gejala di basis pengetahuan dengan fakta masukan *user* yang merespons persetujuan "YA".
- Apabila terdapat subset kemunculan kondisi yang relevan (selaras), dihitung formula kecocokan: `(jumlah sampel gejala relevan / total volume gejala indikator) * 100`.
- Algoritma melakukan *sorting* untuk mengeluarkan presisi diagnosis tertata, diurutkan mulai dari parameter presentase probabilitas kerusakan paling tinggi mendatar ke batas paling rendah.

### 4. Antarmuka Pengguna/GUI (Tkinter Application)
Struktur perancangan visual dikelola oleh *Class* OOP bernama `AplikasiPakarKomputer` memakai ekstensi standar `tkinter`. Siklus *lifecycle* antarmukanya beroperasi melalui tahap-tahapan ini:
- Menginisialisasi *mainframe windowing* berdimensi presisi (400x250 piksel).
- Merender pelabelan sambutan awal bersama *triggering button* eksekutor "Mulai Diagnosa".
- Selama siklus interaksi kuesioner diagnosis, variabel konter `self.indeks_pertanyaan` mencatat tahapan jejak antrian pertanyaan saat ini, dibalut tombol interaksi "YA" dan "TIDAK".
- Setiap persetujuan penekanan komando ("YA") akan mendorong fungsi sisipan parameter pada *List* memori log `self.gejala_terpilih`.
- Siklus pengulangan interaksi (looper) berjalan hingga kuesioner melampaui rentangan total batasan variabel riwayat panjang pertanyaan.
- Terminasi tahapan pertanyaan akan mengalihkan perintah ke *Method* rujukan fungsi sinkron `proses_hasil()`, yang lantas mengekstrak log daftar hasil pengujian gejala untuk ditransmisikan kepada Mesin Inferensi Utama (`diagnosa()`).
- Data kalkulatif disajikan final ke muka panel notifikasi layar via utilisasi modul internal `messagebox`.

## Cara Menjalankan Program

Pastikan *environment* Python standar telah terinstal di dalam komputer. Jalankan aplikasi melalui instruksi CLI Terminal bawaan sebagai berikut:

```bash
python tugas_pert4.py
```
