# UAS Pemrograman Dasar
# Nama : Dimas Kusuma Prajabakti
# NIM  : 26241100

print("=== SISTEM PENILAIAN MAHASISWA ===")

# 1. Variabel dan input pengguna
nama = input("Masukkan nama mahasiswa: ")
nim = input("Masukkan NIM: ")
nilai_tugas = float(input("Masukkan nilai tugas: "))
nilai_uts = float(input("Masukkan nilai UTS: "))
nilai_uas = float(input("Masukkan nilai UAS: "))

# 2. Operasi aritmatika
rata_rata = (nilai_tugas + nilai_uts + nilai_uas) / 3

# 3. Komparasi
nilai_minimum = rata_rata >= 75

# 4. Logika Boolean (AND)
lulus = nilai_minimum and nilai_uas >= 70

# 5. Percabangan IF, ELIF, ELSE
if lulus:
    status = "LULUS"
elif rata_rata >= 60:
    status = "REMEDIAL"
else:
    status = "TIDAK LULUS"

# 6. Menampilkan hasil
print("\n=== HASIL PENILAIAN ===")
print("Nama       :", nama)
print("NIM        :", nim)
print("Rata-rata  :", round(rata_rata, 2))
print("Komparasi  :", nilai_minimum)
print("Boolean    :", lulus)
print("Status     :", status)