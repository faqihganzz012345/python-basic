import csv

# baca semua data dari csv
with open("keuangan.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    data = list(reader)
print(data)

print("\n")

# 1. Tampilkan semua data
print(" 📌 semua data: ")

for row in data:
    print(f"{row['Tanggal']} | {row['Keterangan']} | {row['Kategori']} | {row['Jumlah']} ")

print("\n")

# 2. hitung semua peneluaran 
total = sum(int(row['Jumlah']) for row in data)
print(f" 💰 Total Pengeluaran: Rp.{total}")
# 3. Hitung Total  Per Kategori
kategori_total = {}
for row in data:
    kategori = row["Kategori"]
    jumlah = int(row["Jumlah"])
    if kategori not in kategori_total:
        kategori_total[kategori] = 0
    kategori_total[kategori] += jumlah

print("pengurangan per kategori : ")
for kategori, jumlah in kategori_total.items():
    print(f"- {kategori} : Rp.{jumlah}")




