print("\n")
print("----------------<,{-},>-------------------")
print("\n")
jadwal_piket_hari_ini = ["ahmad","muhammad", "faiz"]

print("jadwal piket hari ini")

for item in jadwal_piket_hari_ini:

    print(f"- {item}")

print("\n")

rukun_islam = ("syahadat", "sholat", "zakat", "puasa", "haji")

print("rukun islam:")

for i in range(len(rukun_islam)):
    print(f"{i + 1}, {rukun_islam[i]}")

print("\n")

rukun_iman = ("iman kepada Allah", "iman kepada malaikat", "iman kepada rasul", "iman kepada kitab2nya", "iman kepada hari akhir", "iman kepda takdir")

print("rukun iman:")

for item in rukun_iman:

    print(f"- {item}")
    

    print("\n")

kitab_pelajaran = {"kitab tajwid", "kitab fiqh", "kitab akidah"}
print("pelajaran kitab: ",kitab_pelajaran)

for item in kitab_pelajaran:

    print(f"- {item}")
print("\n")
print("biodata santri :")
biodata = {
    "nama:": "haidar",
    "kelas:": "10 sma",
    "hafalan juz:": "15 juz"
}
for key, isi in biodata.items():
    print(f"{key} {isi}")