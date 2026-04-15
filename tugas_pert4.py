import tkinter as tk
from tkinter import messagebox

database_kerusakan = {
    "RAM Rusak": {
        "gejala": {"komputer_sering_restart", "muncul_bluescreen", "bunyi_beep_panjang", "komputer_tidak_bisa_booting"},
        "solusi": "Cabut RAM, bersihkan pin kuningan dengan penghapus, pasang kembali. Jika masih error, ganti RAM.",
    },
    "Power Supply (PSU) Lemah": {
        "gejala": {"komputer_mati_sendiri", "komputer_tidak_menyala", "bau_terbakar", "komputer_sering_restart"},
        "solusi": "Periksa kabel power, cek tegangan PSU dengan multimeter. Jika tidak stabil, ganti PSU.",
    },
    "Overheat (Prosesor)": {
        "gejala": {"komputer_mati_sendiri", "komputer_terasa_panas", "performa_lambat", "komputer_sering_restart", "kipas_berisik"},
        "solusi": "Bersihkan heatsink & kipas dari debu, ganti pasta thermal, pastikan sirkulasi udara baik.",
    },
    "VGA/GPU Bermasalah": {
        "gejala": {"layar_bergaris", "muncul_bluescreen", "layar_gelap_tidak_tampil", "artefak_pada_layar"},
        "solusi": "Cabut & pasang ulang VGA, bersihkan pin konektor, update/reinstall driver VGA.",
    },
    "Hardisk/SSD Corrupt": {
        "gejala": {"komputer_tidak_bisa_booting", "performa_lambat", "muncul_bluescreen", "bunyi_klik_pada_hardisk", "file_hilang_atau_corrupt"},
        "solusi": "Jalankan CHKDSK, backup data segera, cek kesehatan disk dengan CrystalDiskInfo. Ganti jika perlu.",
    },
    "Motherboard Rusak": {
        "gejala": {"komputer_tidak_menyala", "bunyi_beep_panjang", "bau_terbakar", "komputer_tidak_bisa_booting", "usb_port_tidak_berfungsi"},
        "solusi": "Periksa kapasitor (kembung?), reset BIOS (cabut baterai CMOS 30 detik), bawa ke teknisi jika ada komponen terbakar.",
    },
    "Kipas (Fan) Rusak": {
        "gejala": {"kipas_berisik", "kipas_tidak_berputar", "komputer_terasa_panas", "komputer_mati_sendiri"},
        "solusi": "Bersihkan kipas dari debu, beri pelumas bearing, cek konektor. Ganti kipas jika tidak berputar.",
    },
}

#list gejala
semua_gejala = [
    ("komputer_sering_restart", "Apakah komputer sering restart sendiri?"),
    ("muncul_bluescreen", "Apakah muncul Blue Screen (BSOD)?"),
    ("bunyi_beep_panjang", "Apakah terdengar bunyi beep panjang saat dinyalakan?"),
    ("komputer_tidak_bisa_booting", "Apakah komputer gagal booting ke Windows?"),
    ("komputer_mati_sendiri", "Apakah komputer tiba-tiba mati sendiri?"),
    ("komputer_tidak_menyala", "Apakah komputer tidak mau menyala sama sekali?"),
    ("bau_terbakar", "Apakah tercium bau terbakar dari komputer?"),
    ("komputer_terasa_panas", "Apakah komputer/laptop terasa sangat panas?"),
    ("performa_lambat", "Apakah performa komputer sangat lambat?"),
    ("kipas_berisik", "Apakah kipas/fan berbunyi sangat berisik?"),
    ("layar_bergaris", "Apakah layar menampilkan garis-garis?"),
    ("layar_gelap_tidak_tampil", "Apakah layar gelap/tidak menampilkan gambar?"),
    ("artefak_pada_layar", "Apakah muncul artefak (titik warna) pada layar?"),
    ("bunyi_klik_pada_hardisk", "Apakah terdengar bunyi klik dari hardisk?"),
    ("file_hilang_atau_corrupt", "Apakah ada file hilang atau corrupt?"),
    ("usb_port_tidak_berfungsi", "Apakah port USB tidak berfungsi?"),
    ("kipas_tidak_berputar", "Apakah kipas/fan tidak berputar sama sekali?"),
]

def diagnosa(gejala_user):
    hasil = []
    for kerusakan, data in database_kerusakan.items():
        gejala_kerusakan = data["gejala"]
        cocok = gejala_kerusakan & set(gejala_user)
        if cocok:
            persen = len(cocok) / len(gejala_kerusakan) * 100
            hasil.append({
                "kerusakan": kerusakan,
                "persen": persen,
                "cocok": len(cocok),
                "total": len(gejala_kerusakan),
                "solusi": data["solusi"],
            })
    hasil.sort(key=lambda x: x["persen"], reverse=True)
    return hasil

class AplikasiPakarKomputer:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa Kerusakan Komputer")
        self.gejala_terpilih = []
        self.indeks_pertanyaan = 0

        #label pertanyaan
        self.label_tanya = tk.Label(root, text="Selamat Datang di Sistem Pakar\nDiagnosa Kerusakan Komputer", font=("Arial", 12))
        self.label_tanya.pack(pady=20)

        #tombol mulai
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", command=self.mulai_tanya)
        self.btn_mulai.pack(pady=10)

        #frame tombol jawaban (disembunyikan di awal)
        self.frame_jawaban = tk.Frame(root)
        self.btn_ya = tk.Button(self.frame_jawaban, text="YA", command=lambda: self.jawab('y'))
        self.btn_tidak = tk.Button(self.frame_jawaban, text="TIDAK", command=lambda: self.jawab('t'))
        self.btn_ya.pack(side=tk.LEFT, padx=10)
        self.btn_tidak.pack(side=tk.LEFT, padx=10)

    def mulai_tanya(self):
        self.gejala_terpilih = []
        self.indeks_pertanyaan = 0
        self.btn_mulai.pack_forget()
        self.frame_jawaban.pack(pady=20)
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.indeks_pertanyaan < len(semua_gejala):
            kode, teks = semua_gejala[self.indeks_pertanyaan]
            self.label_tanya.config(text=teks)
        else:
            self.proses_hasil()

    def jawab(self, respon):
        if respon == 'y':
            kode = semua_gejala[self.indeks_pertanyaan][0]
            self.gejala_terpilih.append(kode)
        self.indeks_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_hasil(self):
        hasil = diagnosa(self.gejala_terpilih)

        if not hasil:
            kesimpulan = (
                "Tidak ada kerusakan yang terdeteksi.\n\n"
                "Saran: Konsultasikan ke teknisi komputer\n"
                "untuk pemeriksaan lebih lanjut."
            )
        else:
            lines = []
            for i, h in enumerate(hasil, 1):
                lines.append(
                    f"{i}. {h['kerusakan']} "
                    f"(Kecocokan: {h['persen']:.0f}%)\n"
                    f"   Solusi: {h['solusi']}"
                )
            kesimpulan = "\n\n".join(lines)

        messagebox.showinfo("Hasil Diagnosa", f"Berdasarkan gejala Anda:\n\n{kesimpulan}")

        self.frame_jawaban.pack_forget()
        self.btn_mulai.pack(pady=10)
        self.label_tanya.config(text="Diagnosa Selesai. Mau diulang apa gak nih?")

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x250")
    app = AplikasiPakarKomputer(root)
    root.mainloop()
