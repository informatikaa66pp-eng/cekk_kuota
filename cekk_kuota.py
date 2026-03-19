# cek_kuota.py
# Program untuk menghitung sisa kuota internet dan mengecek apakah cukup untuk besok

# Input sisa kuota saat ini dalam MB
sisa_kuota = int(input("Masukkan sisa kuota saat ini (MB): "))

# Input pemakaian kuota hari ini dalam MB
pemakaian_hari_ini = int(input("Masukkan pemakaian kuota hari ini (MB): "))

# Hitung sisa kuota setelah pemakaian
sisa_kuota -= pemakaian_hari_ini

# Tentukan pesan berdasarkan sisa kuota
if sisa_kuota < 0:
    pesan = "Tidak cukup, harus libur internetan dulu nih!"
elif sisa_kuota >= 500:
    pesan = "Masih cukup untuk besok"
else:
    pesan = "Kuota hampir habis, gunakan dengan hemat"

# Tampilkan hasil ke layar
print(pesan)

# Simpan input dan hasil ke file hasil_cek_kuota.txt agar bisa diunggah ke GitHub atau Drive
with open("hasil_cek_kuota.txt", "w") as file:
    file.write(f"Sisa kuota awal: {sisa_kuota + pemakaian_hari_ini} MB\n")
    file.write(f"Pemakaian hari ini: {pemakaian_hari_ini} MB\n")
    file.write(f"Sisa kuota sekarang: {sisa_kuota} MB\n")
    file.write(f"Hasil: {pesan}\n")

print("Hasil telah disimpan ke file 'hasil_cek_kuota.txt'")