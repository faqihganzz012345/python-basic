print("\r")
print("===========kumpulan doa sehari hari==============")

def doa_bangun_tidur():
    print("alhamdulillahi laziy ahyanan ba'dama amatana wa ilaihinnusyur")

def doa_sebelum_tidur():
    print("bismika allahumma amutu wa ahya")

def doa_sebelum_makan():
    print("bismillah")

def doa_sesudah_makan():
    print("alhamdulillah")


print("\r")
      
print("=========== hitung uang ============")

def tambah_bonus(uang_list):
    uang_tambah = list(map(lambda uang: uang + 5000,uang_list))

    return uang_tambah

def filter_boros(uang_list):
    uang_boros = list(filter(lambda uang_gede: uang_gede >= 50000,uang_list))

    return uang_boros

print("\n")

print("================= ranking.py ===================")

def urutan(ranking_list):
    return list(sorted(ranking_list, reverse=True))
def terbesar(ranking_terbesar):
    return max(ranking_terbesar)
def terkecil(ranking_terkecil):
    return min(ranking_terkecil)

print("============= emoji mod.py ================")

mood = {
    "senang": "😁",
    "biasa": "😐",
    "sedih": "😥",
    "semangat": "😠"
}

def convert_mood(mood_list):
    moodi = list(map(lambda mood: mood, mood_list))

print("=============== ngaji tracker.py ===============")

total_ngaji(halaman_list):


