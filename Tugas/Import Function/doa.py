def doa_bangun_tidur():
    return"alhamdulillahi laziy ahyanan ba'dama amatana wa ilaihinnusyur"

def doa_sebelum_tidur():
    return"bismika allahumma amutu wa ahya"

def doa_sebelum_makan():
    return"bismillah"

def doa_sesudah_makan():
    return"alhamdulillah"

print("=========== hitung uang ============")

def tambah_bonus(uang_list):
    return list(map(lambda uang: uang + 5000,uang_list))

def filter_boros(uang_list):
    return list(filter(lambda uang_gede: uang_gede >= 50000,uang_list))
