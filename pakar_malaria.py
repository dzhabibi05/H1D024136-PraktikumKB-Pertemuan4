#working memory
gejala_pasien = []

def tanya_gejala(kode_gejala, teks_pertanyaan):
    #menampilkan pertanyaan (simulasi predikat pertanyaan/1 di prolog)
    jawaban = input (f"{teks_pertanyaan} (y/t)").lower()
    # jika jawaban 'y', masukkan ke dalam list gejala
    if jawaban == 'y':
        gejala_pasien.append(kode_gejala)

def jalankan_diagnosa():
    print ("\n Hasil Analisis Sitem")

    #Logika percobaan (sama seperti predikat penyakit/1 di prolog)
    terdeteksi = False
    
    #check Malaria Tertiana
    if "nyeri_otot" in gejala_pasien and "muntah" in gejala_pasien and "kejang" in gejala_pasien:
        print("Anda Terdeteksi: Malaria Tertiana")
        terdeteksi = True
    
    #check malaria quartana
    if "nyeri_otot" in gejala_pasien and "menggigil" in gejala_pasien and "tidak_enak_badan" in gejala_pasien:
        print("Anda Terdeteksi: Malaria Quartana")
        terdeteksi = True

    if "keringat_dingin" in gejala_pasien and "sakit_kepala" in gejala_pasien and "mimisan" in gejala_pasien:
        print("Anda Terdeteksi: Malaria Tropika")
        terdeteksi = True
    
    if not terdeteksi:
        print("Tidak terdeteksi penyakit malaria berdasarkan gejala yang anda masukkan.")

gejala_pasien = []

def tanya_gejala(kode_gejala, teks_pertanyaan):
    #menampilkan pertanyaan (simulasi predikat pertanyaan/1 di prolog)
    jawaban = input (f"{teks_pertanyaan} (y/t)").lower()
    # jika jawaban 'y', masukkan ke dalam list gejala
    if jawaban == 'y':
        gejala_pasien.append(kode_gejala)

def jalankan_diagnosa():
    print("\n Hasil Analisis Sistem")

    #Logika percobaan (sama seperti predikat penyakit/1 di prolog)
    terdeteksi = False
    
    #check Malaria Tertiana
    if "nyeri_otot" in gejala_pasien and "muntah" in gejala_pasien and "kejang" in gejala_pasien:
        print("Anda Terdeteksi: Malaria Tertiana")
        terdeteksi = True
    
    #check malaria quartana
    if "nyeri_otot" in gejala_pasien and "menggigil" in gejala_pasien and "tidak_enak_badan" in gejala_pasien:
        print("Anda Terdeteksi: Malaria Quartana")
        terdeteksi = True

    if "keringat_dingin" in gejala_pasien and "sakit_kepala" in gejala_pasien and "mimisan" in gejala_pasien:
        print("Anda Terdeteksi: Malaria Tropika")
        terdeteksi = True
    
    if not terdeteksi:
        print("Tidak terdeteksi penyakit malaria berdasarkan gejala yang anda masukkan.")

def main():
    print("== SISTEM PAKAR DIAGNOSA MALARIA ==")
    print("jawablah pertanyaan berikut dengan 'y' untuk Ya atau 't' untuk Tidak\n")


    tanya_gejala("nyeri_otot", "Apakah anda merasa nyeri otot?")
    tanya_gejala("muntah", "Apakah anda muntah-muntah?")
    tanya_gejala("kejang", "Apakah anda mengalamai kejang?")
    tanya_gejala("mengigil", "Apakah anda sering mengigil?")
    tanya_gejala("tidak_enak_badan", "Apakah anda merasa tidak enak badan?")
    tanya_gejala("demam", "Apakah anda mengalami demam?")

    jalankan_diagnosa()

main()

