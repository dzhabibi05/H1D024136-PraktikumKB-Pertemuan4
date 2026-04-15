import tkinter as tk
from tkinter import messagebox

database_penyakit = {
    "Malaria Tertiana": {"nyeri_otot", "muntah", "kejang"},
    "Malaria Quartana": {"menggigil", "tidak_enak_badan", "nyeri_otot"},
    "Malaria Tropika": {"keringat_dingin", "sakit_kepala", "mimisan", "mual"},
    "Malaria Pernisiosa": {"menggigil", "tidak_enak_badan", "demam", "mimisan", "mual"}
}

semua_gejala = [
    ("nyeri_otot", "Apakah anda merasa nyeri otot?"),
    ("muntah", "Apakah anda muntah-muntah?"),
    ("kejang", "Apakah anda mengalami kejang-kejang?"),
    ("menggigil", "Apakah anda seing menggigil?"),
    ("tidak_enak_badan", "Apakah anda merasa tidak enak badan?"),
    ("keringat_dingin", "Apakah anda keluar keringat dingin?"),
    ("sakit_kepala", "Apakah anda merasa sakit kepala?"),
    ("mimisan", "Apakah anda mengalami mimisan?"),
    ("mual", "Apakah anda merasa mual?"),
    ("demam", "Apakah anda mengalami demam?")
]

class AplikasiPakar:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa Malaria")
        self.gejala_terpilih = []
        self.indeks_pertanyaan = 0

        #label pertanyaan
        self.label_tanya = tk.Label(root, text = "Selamat Datang di Sistem Pakar", font=("Arial", 12))
        self.label_tanya.pack(pady=20)

        #tombol mulai
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", command=self.mulai_tanya)
        self.btn_mulai.pack(pady=10)

        #frame tombol jawaban (disembunyikan di awal)
        self.frame_jawaban = tk.Frame(root)
        self.btn_ya= tk.Button(self.frame_jawaban, text="YA", command=lambda: self.jawab('y'))
        self.btn_tidak= tk.Button(self.frame_jawaban, text="TIDAK", command=lambda: self.jawab('t'))
        self.btn_ya.pack(side=tk.LEFT, padx=10)
        self.btn_tidak.pack(side=tk.LEFT, padx=10)
    
    def mulai_tanya(self):
        self.gejala_terpilih=[]
        self.indeks_pertanyaan=0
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
        hasil = []
        for penyakit, syarat in database_penyakit.items():

            if all(s in self.gejala_terpilih for s in syarat):
                hasil.append(penyakit)
        
        kesimpulan = ", ".join(hasil) if hasil else "Tidak terdeteksi penyakit"
        messagebox.showinfo("Hasil Diagnosa", f"Berdasarkan gejala Anda:\n\n{kesimpulan}")

        self.frame_jawaban.pack_forget()
        self.btn_mulai.pack(pady=10)
        self.label_tanya.config(text="Diagnosa Selesai. ingin mengulang?")


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x250")
    app = AplikasiPakar(root)
    root.mainloop()



