import requests

print("--------JADWAL SHOLAT----------")
print("1. JADWAL SHOLAT SESUAI KOTA: ")
print("2. JADWAL SHOLAT SESUAI TANGGAL: ")

pilihan = input("\npilih 1/2: ")

# logika pemilihan 

if pilihan == "1":
    kota = input("MASUKAN NAMA KOTA: ")
    link = f"https://api.aladhan.com/v1/timingsByCity?city={kota}&country=Indonesia&method=20"

elif pilihan == "2":
    kota = input("MASUKAN NAMA KOTA: ")
    tanggal = input("MASUKAN TANGGGAL DD-MM-YYY: ")
    link = f"https://api.aladhan.com/v1/timingsByCity/{tanggal}?city={kota}&country=Indonesia&method=20"

else:
    print("ERRORRR.....!!!!")

# buat ngambil data dari link
respon = requests.get(link)
data = respon.json()

waktu = data['data'] ['timings']
tanggal = data['data'] ['date'] ['hijri'] ['date']


print("\n========== JADWAL SHOLAT ===========")
print("KOTA :" ,kota)
print("TANGGAL HIJRIAH :" ,tanggal)
print("\n===========================================")

print("WAKTU SHOLAT SHUBUH: " ,waktu['Fajr'])
print("WAKTU SHOLAT DZUHUR: " ,waktu['Dhuhr'])
print("WAKTU SHOLAT ASHAR: ", waktu['Asr'])
print("WAKTU SHOLAT MAGRIBA: " ,waktu['Maghrib'])
print("WAKTU SHOLAT ISYA: " ,waktu['Isha'])



