#rekursif
def ConanPart6(level):
   if level < 0:
      return "Akses ditolak!!!"
   
   missions = ["Operasi Raven", "Operasi Cobra", "Operasi Phantom", "Operasi Eclipse", "Boss Meeting"]
   posisi = level % 5
   if posisi == 0:
      return ["Boss Metting"]
   return [missions[posisi - 1]] + ConanPart6(level + 1)

#JANGAN DIUBAH TESTCASENYA
print(ConanPart6(1))
print(ConanPart6(3))
print(ConanPart6(9))
print(ConanPart6(10))
print(ConanPart6(0))
print(ConanPart6(-1))
print(ConanPart6(-99))
print(ConanPart6(36))


#dictionary
def ConanPart4(data):
    secret_code = ""
    for member_id, info in data.items():
        id = member_id.split("_")
        code = info["Code"]
        if int(id[1]) % 4 == 0:
            secret_code += code[2]
            secret_code =  secret_code[:4]
    reverse_code = secret_code[::-1]
    print(f"Secret Code:", secret_code)
    print(f"Reverse Code:", reverse_code)
    print("\nAgen Menyamar : ")
    for member_id, info in data.items():
        id = member_id.split("_")
        nama = info["Nama"]
        code = info["Code"]
        if code == secret_code:
            print(f"{nama} - {secret_code}")
        elif code == reverse_code:
            print(f"{nama} - {reverse_code}")
        else:
            None
    print("")
    city_statis = {}
    for info in data.values():
        kota = info["Kota"]
        if kota in city_statis:
            city_statis[kota] += 1
        else:
            city_statis[kota] = 1
    print(f"Statistik Kota :")
    for x, y in city_statis.items():
        print(f"{x}: {y}")
    print("")
    tokyo_detektif = []
    for info in data.values():
        kota = info["Kota"]
        peran = info["Peran"]
        if kota == "Tokyo" and peran == "Detektif":
            tokyo_detektif.append(info["Nama"])
    print(f"Detektif di Tokyo :")
    for i in tokyo_detektif:
        print(i)

# KODE DI BAWAH JANGAN DIUBAH YA GES :))))
data = {
    "id_1": {"Nama": "Gin", "Code": "GHXY", "Kota": "Tokyo", "Peran": "Eksekutor"},
    "id_2": {"Nama": "Vodka", "Code": "ABCD", "Kota": "Osaka", "Peran": "Asisten"},
    "id_3": {"Nama": "Kir", "Code": "KLMN", "Kota": "Kyoto", "Peran": "Reporter"},
    "id_4": {"Nama": "Chianti", "Code": "XPYZ", "Kota": "Osaka", "Peran": "Sniper"},
    "id_5": {"Nama": "Amuro Tooru", "Code": "EFGH", "Kota": "Tokyo", "Peran": "Intel"},
    "id_6": {"Nama": "Akai Shuichi", "Code": "YSIN", "Kota": "Tokyo", "Peran": "Sniper"},
    "id_7": {"Nama": "Korn", "Code": "MNOP", "Kota": "Kyoto", "Peran": "Sniper"},
    "id_8": {"Nama": "Camel", "Code": "QRST", "Kota": "Tokyo", "Peran": "Agen"},
    "id_9": {"Nama": "Vermouth", "Code": "UVWX", "Kota": "Osaka", "Peran": "Penyamaran"},
    "id_10": {"Nama": "Rum", "Code": "YZAB", "Kota": "Kyoto", "Peran": "Boss"},
    "id_11": {"Nama": "Sherry", "Code": "CDEF", "Kota": "Tokyo", "Peran": "Ilmuwan"},
    "id_12": {"Nama": "James Black", "Code": "GHIJ", "Kota": "Tokyo", "Peran": "Pimpinan"},
    "id_13": {"Nama": "Andre Camel", "Code": "KLMO", "Kota": "Osaka", "Peran": "Agen"},
    "id_14": {"Nama": "Hidemi Hondou", "Code": "PQRS", "Kota": "Kyoto", "Peran": "Reporter"},
    "id_15": {"Nama": "Masumi Sera", "Code": "TUVW", "Kota": "Tokyo", "Peran": "Detektif"},
    "id_16": {"Nama": "Subaru Okiya", "Code": "LMNO", "Kota": "Tokyo", "Peran": "Peneliti"},
    "id_17": {"Nama": "Ran Mouri", "Code": "WXYZ", "Kota": "Osaka", "Peran": "Pelajar"},
    "id_18": {"Nama": "Kogoro Mouri", "Code": "ABEF", "Kota": "Tokyo", "Peran": "Detektif"},
    "id_19": {"Nama": "Conan Edogawa", "Code": "CXYZ", "Kota": "Tokyo", "Peran": "Detektif"},
    "id_20": {"Nama": "Jodie Starling", "Code": "NISY", "Kota": "Tokyo", "Peran": "Guru"}
}
ConanPart4(data)
#beda soal
def hero(data):
    hunters = data["hunters"]
    elements = data["elements"]
    query = data["query"]

    
    if query.get("RANK_HUNTER"):
        print("=== RANK HUNTER ===")
        total = {}
        for hunter, info in hunters.items():
            total[hunter] = sum(info["skills"].values())
       
        sorted_total = sorted(total.items(), key=lambda x: x[1], reverse=True)
        for name, power in sorted_total:
            print(f"{name}: {power}")
 
    if query.get("RESONANCE"):
        el = query.get("RESONANCE")
        print(f"\n=== RESONANCE: {el} ===")
        for skill, desc in elements.items():
            if el in desc.split():
                print(f"{skill} -> {desc}")

    if query.get("RANK_HUNTER") == False and query.get("RESONANCE") is None:
        print("Analisis Terlarang. Kamu Tidak Bisa Mengakses File Ini")

# Data Uji
data = {
    "hunters": {
        "Sung Jinwoo": {"skills": {"Shadow Monarch": 9500, "Dark Slash": 7800, "Ruler Authority": 8800}},
        "Cha Hae-In": {"skills": {"Sword Dance": 8100, "Mana Skin": 6200}},
        "Go Gunhee": {"skills": {"Iron Will": 7000, "National Level": 9000}},
        "Baek Yoonho": {"skills": {"Beast Transformation": 8500, "Claw Strike": 7200, "Iron Will": 6800}}
    },
    "elements": {
        "Shadow Monarch": "dark shadow summon power",
        "Dark Slash": "dark blade swift strike",
        "Ruler Authority": "light ruler command authority",
        "Sword Dance": "light blade swift spin",
        "Mana Skin": "light mana barrier protect",
        "Iron Will": "earth endure barrier protect",
        "National Level": "earth fire command power",
        "Beast Transformation": "beast dark power transform",
        "Claw Strike": "beast swift blade strike"
    },
    "query": {"RANK_HUNTER": True, "RESONANCE": "blade"}
}

hero(data)

def KoalaSorting(a):
    hasil = {}
    for item in a:
        for nama_item, desc in item.items():
            if "tipe" in desc:
                tipe = desc["tipe"]
            else: 
                tipe = "unknown"
            if tipe not in hasil:
                hasil[tipe] = []
            hasil[tipe].append(nama_item)
    return hasil     


#ug 11
# FUNGSI KE_MENIT INI TOLONG UNTUK TIDAK DIUBAH
def ke_menit(jam):
    h, m = jam.split(":")
    return int(h) * 60 + int(m)

# HANYA KERJAKAN KODE DI FUNGSI CONANPART3
def conanPart3(data):
    hasil = []
    for nama, catatan in data:
        skor = 0
        for jam, lokasi, ada_alibi in catatan:
            menit = ke_menit(jam)
            if lokasi == "TKP" and 1200 <= menit <= 1230 and ada_alibi == False:
                skor += 1
        
        hasil.append([skor, nama])
        hasil.sort(reverse=True)
    for skor, nama in hasil:
        print(f"{nama} -> {skor}")
    print(f"Tersangka Utama : {hasil[0][1]}")




# JANGAN UBAH DATA DAN PEMANGGILAN FUNGSI DI BAWAH
data1 = [
    ["Gin", [
        ["20:05", "TKP", False],
        ["20:15", "Hotel", False],
        ["21:00", "Kafe", True]
    ]],
    ["Ran", [
        ["20:10", "Rumah", True],
        ["20:25", "TKP", True]
    ]],
    ["Kogoro", [
        ["20:10", "Kantor", True],
        ["20:31", "TKP", False]
    ]],
    ["Vermouth", [
        ["20:15", "TKP", False],
        ["20:18", "TKP", False],
        ["21:00", "Hotel", False]
    ]]
]
data2 = [
    ["Genta", [
        ["20:10", "Rumah", True],
        ["20:15", "Taman", False],
        ["20:35", "TKP", True]
    ]],
    ["Rum", [
        ["20:05", "TKP", False],
        ["20:15", "Hotel", False],
        ["20:15", "TKP", False],
        ["20:21", "TKP", False],
        ["21:00", "Kafe", True]
    ]],
    ["Yumi", [
        ["20:20", "Kantor", True],
        ["21:00", "TKP", True]
    ]],
    ["Vodka", [
        ["20:13", "TKP", False],
        ["20:21", "TKP", False],
        ["21:00", "Taman", False]
    ]]
]
conanPart3(data1)
conanPart3(data2)

orang = [[6, 5],[1, 2], [3, 1], [3, 2], [4, 6], [6, 5]]
orang2 = [[4,3], [1,2], [2,4], [4,3]]
orang3 = [[3,1], [1,2]]
# print(orang2)
# print(orang)
def jumlah_bus(orang: list):
    orang.sort()
    pembagian = []
    for item in orang:
        u, v = item
        if len(pembagian) == 0:
            pembagian.append(item)
        elif any(u in bus or v in bus for bus in pembagian):
            for bus in range(len(pembagian)):
                if u in pembagian[bus] and not v in pembagian[bus]:
                    pembagian[bus] += [v]
                elif v in pembagian[bus] and not u in pembagian[bus]:
                    pembagian[bus] += [u]
        else:
            pembagian.append(item)       
    return len(pembagian)

# TikTacToe Koala
"""Tugas Mengetahui siapa yang menang
Syarat-Syarat:
1. Output berupa Siapa yang menang,                                     Output = "Player Menang"|"Bot Menang"
2. Draw Jika papan sudah penuh dan tidak ada yang dalam Kondisi menang, Output = "Game diakhiri dengan Draw"
3. Jika tidak ada yang menang dan papan belum penuh maka,               Output = "Game masih berlanjut"
4. Output Berupa Return String

Contoh:
Player Menang
Hasil Akhir
['X', 'X', 'X']
['O', 'O', 'X']
['X', 'O', 'O']
"""

papan = [
    [None,None,None],
    [None,None,None],
    [None,None,None]
]
pemain = [
        [0,1],
                [1,2],
    [2,0],[2,1]            
]
bot = [
    [0,0],      [0,2],
    [1,0],[1,1]
                ,[2,2]
]

def papanKoala(papan,Pemain,Bot):
    for r, c in Pemain:
        papan[r][c] = "X"
    
    for r, c in Bot:
        papan[r][c] = "O"
    def cek_menang(simbol):
        for i in range(3):
            if papan[i][0] == papan[i][1] == papan[i][2] == simbol:
                return True
        for j in range(3):
            if papan[0][j] == papan[1][j] == papan[2][j] == simbol:
                return True
        if papan[0][0] == papan[1][1] == papan[2][2] == simbol:
            return True
        if papan[0][2] == papan[1][1] == papan[2][0] == simbol:
            return True
        return False
    def cek_none():
        for i in papan:
            for j in i:
                if j == None:
                    return True 
        return False
            
    status = ""
    if cek_menang("X"):
        status = "Player Menang"
    elif cek_menang("O"):
        status = "Bot Menang"
    elif cek_none():
        status = "Game masih berlanjut"
    else:
        status = "Game diakhiri dengan Draw"
    hasil_akhir = "\n".join([str(baris) for baris in papan])
    return f"{status}\nHasil Akhir\n{hasil_akhir}"
                            


#ug
def cari_buku(daftar_judul, hanya_tersedia=False):
    total_ditemukan = 0
    try:
        with open("buku.txt", "r") as file:
            data_buku = file.readlines()
    except FileNotFoundError:
        print("File buku.txt tidak ditemukan.")
        return
    
    for judul_dicari in daftar_judul:
        ditemukan_per_judul = False
        
        for data in data_buku:
            info = data.strip().split("|")
            if len(info) < 4:
                continue
            judul, penulis, tahun, status = info
            
            if judul_dicari.lower() in judul.lower():
                if hanya_tersedia and status.strip().lower() != "tersedia":
                    continue
            
            print("==============================")
            print(f"Judul   : {judul}")
            print(f"Penulis : {penulis}")
            print(f"Tahun   : {tahun}")
            print(f"Status  : {status}")
            print("==============================")
                
            ditemukan_per_judul = True
            total_ditemukan += 1
        
        if not ditemukan_per_judul:
            print(f"Buku '{judul_dicari}' tidak ditemukan / tidak tersedia")

    print(f"Total buku ditemukan: {total_ditemukan}")


# TEST CASE DI BAWAH JANGAN DIUBAH YA!!!
cari_buku(["python", "data", "cihuy"])
print("\n"+"-"*30+"\n")
cari_buku(["cyber", "learning"], hanya_tersedia=True)
print("\n"+"-"*30+"\n")
cari_buku(["system", "code"])
print("\n"+"-"*30+"\n")
cari_buku(["data"], hanya_tersedia=True)
print("\n"+"-"*30+"\n")
cari_buku(["Blockchain", "Quantum"])
print("\n"+"-"*30+"\n")
cari_buku(["bAsIcS","cOncEPTs"])


def parse_winner(filename):
    try:
        with open(filename, "r") as file:
            pertandingan = file.readlines()
            
        for baris in pertandingan:
            if not baris.strip():
                continue
            data = baris.strip().split()
            
            skor1 = int(data[1])
            skor2 = int(data[3])
            
            if skor1 > skor2:
                print(f"Winner: {data[0]}")
            elif skor2 > skor1:
                print(f"Winner: {data[4]}")
            else:
                print("No Winner: Draw")
                
    except FileNotFoundError:
        print(f"File {filename} tidak ditemukan.")

parse_winner("LaLiga.txt")
parse_winner("PremierLeague.txt")
parse_winner("UCL.txt")


import re
"""
Soal:
Cari Teks di Dalam Nada.txt yang Diampit oleh "
Contoh:

Pak Wombat,
mengajarkan gerakan pertama: "Goyang
Eucalyptus".
Aku sudah bisa melakukan "Lompat Pohon"

output = '"Goyang Eucalyptus","Lompat Pohon"'
Dalam bentuk String

Hint:
BisaFungsi String startswith('"') atau j.endswith('"') untuk menemukan awalan dan akhiran
"""
def gerakan(filename):
    try:
        with open(filename, "r") as file:
            konten = file.read()
        
        konten_bersih = konten.replace("\n", " ")
        
        hasil = re.findall(r'("[^"]*")', konten_bersih)
        output = ",".join(hasil)
        return output
    except FileNotFoundError:
        return ""
print(gerakan("SoalKoala/Nada1.txt"))        
print(gerakan("SoalKoala/Nada2.txt"))   
print(gerakan("SoalKoala/Nada3.txt"))   
print(gerakan("SoalKoala/Nada4.txt"))   
        
import os
import sys


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
def parse_winner(filename):
    try:
        with open(filename, "r", encoding='utf-8') as file:
            pertandingan = file.readlines()
            
        for baris in pertandingan:
            if not baris.strip():
                continue
            data = baris.strip().split()
            
            skor1 = int(data[1])
            skor2 = int(data[3])
            
            if skor1 > skor2:
                print(f"Winner: {data[0]}")
            elif skor2 > skor1:
                print(f"Winner: {data[4]}")
            else:
                print("No Winner: Draw")
                
    except FileNotFoundError:
        print(f"File {filename} tidak ditemukan.")

parse_winner("D:/Pemrosesan Hasil Pertandingan-20260423T025931Z-3-001/Pemrosesan Hasil Pertandingan/LaLiga.txt")
parse_winner("D:/Pemrosesan Hasil Pertandingan-20260423T025931Z-3-001/Pemrosesan Hasil Pertandingan/PremierLeague.txt")
parse_winner("D:/Pemrosesan Hasil Pertandingan-20260423T025931Z-3-001/Pemrosesan Hasil Pertandingan/UCL.txt")



def conanPart4(data):
    pass


#JANGAN DIUBAH YG BAWAH
data = (
    (
        "V001",
        "Tokyo",
        (
            ("Senin", 20, 23),
            ("Rabu", 19, 22),
            ("Jumat", 21, 22)
        ),
        "A"
    ),

    (
        "X210",
        "Osaka",
        (
            ("Selasa", 18, 20),
            ("Kamis", 19, 21)
        ),
        "N"
    ),

    (
        "A177",
        "Tokyo",
        (
            ("Senin", 21, 24),
            ("Kamis", 20, 23),
            ("Sabtu", 18, 22)
        ),
        "N"
    ),

    (
        "B404",
        "Tokyo",
        (
            ("Selasa", 20, 21),
            ("Rabu", 20, 22),
            ("Minggu", 19, 23)
        ),
        "A"
    ),

    (
        "C302",
        "Kyoto",
        (
            ("Senin", 19, 21),
            ("Jumat", 20, 22),
            ("Sabtu", 18, 19)
        ),
        "A"
    ),

    (
        "D818",
        "Tokyo",
        (
            ("Senin", 18, 22),
            ("Selasa", 19, 23),
            ("Kamis", 20, 21),
            ("Minggu", 21, 24)
        ),
        "A"
    ),

    (
        "E515",
        "Tokyo",
        (
            ("Rabu", 20, 22),
            ("Jumat", 19, 20)
        ),
        "N"
    ),

    (
        "F777",
        "Osaka",
        (
            ("Senin", 21, 23),
            ("Rabu", 18, 21),
            ("Sabtu", 20, 23)
        ),
        "A"
    ),

    (
        "G909",
        "Tokyo",
        (
            ("Selasa", 20, 24),
            ("Kamis", 19, 22),
            ("Sabtu", 21, 23)
        ),
        "A"
    ),

    (
        "H120",
        "Tokyo",
        (
            ("Senin", 20, 21),
            ("Selasa", 20, 22),
            ("Rabu", 19, 23),
            ("Kamis", 18, 20),
            ("Jumat", 21, 24)
        ),
        "A"
    )
)

conanPart4(data)
def conanPart4(data):
    hasil = []

    for agen in data:
        kode, lokasi, aktivitas, status = agen

        # Filter hanya agen di Tokyo dan aktif
        if lokasi == "Tokyo" and status == "A":
            total_durasi = 0
            jumlah_operasi = len(aktivitas)

            # Hitung total durasi operasi
            for _, masuk, keluar in aktivitas:
                total_durasi += (keluar - masuk)

            hasil.append((kode, total_durasi, jumlah_operasi))

    # Urutkan hasil sesuai aturan
    hasil.sort(key=lambda x: (-x[1], -x[2], x[0]))

    # Tampilkan output
    for kode, durasi, operasi in hasil:
        print(f"{kode} -> {durasi} jam -> {operasi} operasi")

    # Agen paling mencurigakan
    if hasil:
        mencurigakan = hasil[0][0]
        print(f"\nAgen paling mencurigakan: {mencurigakan}")


# Data
data = (
    ("V001", "Tokyo", (("Senin", 20, 23), ("Rabu", 19, 22), ("Jumat", 21, 22)), "A"),
    ("X210", "Osaka", (("Selasa", 18, 20), ("Kamis", 19, 21)), "N"),
    ("A177", "Tokyo", (("Senin", 21, 24), ("Kamis", 20, 23), ("Sabtu", 18, 22)), "N"),
    ("B404", "Tokyo", (("Selasa", 20, 21), ("Rabu", 20, 22), ("Minggu", 19, 23)), "A"),
    ("C302", "Kyoto", (("Senin", 19, 21), ("Jumat", 20, 22), ("Sabtu", 18, 19)), "A"),
    ("D818", "Tokyo", (("Senin", 18, 22), ("Selasa", 19, 23), ("Kamis", 20, 21), ("Minggu", 21, 24)), "A"),
    ("E515", "Tokyo", (("Rabu", 20, 22), ("Jumat", 19, 20)), "N"),
    ("F777", "Osaka", (("Senin", 21, 23), ("Rabu", 18, 21), ("Sabtu", 20, 23)), "A"),
    ("G909", "Tokyo", (("Selasa", 20, 24), ("Kamis", 19, 22), ("Sabtu", 21, 23)), "A"),
    ("H120", "Tokyo", (("Senin", 20, 21), ("Selasa", 20, 22), ("Rabu", 19, 23), ("Kamis", 18, 20), ("Jumat", 21, 24)), "A"),
)

# Jalankan fungsi
conanPart4(data)


def hitung_jarak(titik1, titik2):
    dimensi = len(titik1)
    
    if dimensi == 0:
        # TODO
        pass
    
    elif dimensi == 1:
        # TODO
        pass
    
    elif dimensi == 2:
        # TODO
        pass
    
    elif dimensi == 3:
        # TODO
        pass
    
    elif dimensi == 4:
        # Periksa anomali secara BERURUTAN!
        # TODO: Anomali Cermin
        # TODO: Anomali Resonansi
        # TODO: Anomali Palindrom
        # TODO: Anomali Kolaps (default)
        import math

import math

def hitung_jarak(titik1, titik2):
    dimensi = len(titik1)

    if dimensi == 0:
      
        return None

    elif dimensi == 1:
       
        return abs(titik1[0] - titik2[0])

    elif dimensi == 2:
       
        return math.sqrt(
            (titik1[0] - titik2[0]) ** 2 +
            (titik1[1] - titik2[1]) ** 2
        )

    elif dimensi == 3:
        
        total_kubik = (
            (titik1[0] - titik2[0]) ** 3 +
            (titik1[1] - titik2[1]) ** 3 +
            (titik1[2] - titik2[2]) ** 3
        )

        if total_kubik < 0:
            return -(-total_kubik) ** (1/3)

        return total_kubik ** (1/3)

    elif dimensi == 4:
      
        if titik2 == titik1[::-1]:
            return 0.0

      
        elif sum(titik1) == sum(titik2):
            return float('inf')

       
        elif titik1 == titik1[::-1]:
            return sum(titik1 + titik2)

      
        else:
            return min(titik1 + titik2)
        
def isekaiTrade(data):
    rute_dict = {}
    
    
    for asal, tujuan, barang, koin in data:
        rute = (asal, tujuan)
        
        if rute not in rute_dict:
            rute_dict[rute] = {'total_koin': 0, 'jumlah_transaksi': 0}
            
        rute_dict[rute]['total_koin'] += koin
        rute_dict[rute]['jumlah_transaksi'] += 1
        
  
    list_rute = []
    for rute, info in rute_dict.items():
        list_rute.append((rute, info['total_koin'], info['jumlah_transaksi']))
        
 
    list_rute.sort(key=lambda x: x[1], reverse=True)
    
  
    print("=== LAPORAN RUTE PERDAGANGAN ===")
    for rute, total_koin, transaksi in list_rute:
        print(f"{rute} -> Total: {total_koin} koin | Transaksi: {transaksi}")
        
    print()
    
   
    maks_transaksi = max(info['jumlah_transaksi'] for info in rute_dict.values())
    
    print("=== RUTE TERSIBUK ===")
    for rute, info in rute_dict.items():
        if info['jumlah_transaksi'] == maks_transaksi:
            print(f"{rute} -> {info['jumlah_transaksi']} transaksi")

# Data Transaksi
data = (
    ("Eldoria",   "Varheim",   "Rempah",     450),
    ("Varheim",   "Eldoria",   "Besi",       300),
    ("Eldoria",   "Varheim",   "Sutra",      600),
    ("Sandara",   "Eldoria",   "Pasir Emas", 800),
    ("Varheim",   "Sandara",   "Kayu",       200),
    ("Sandara",   "Varheim",   "Batu Rune",  550),
    ("Varheim",   "Sandara",   "Buku Sihir", 400),
    ("Eldoria",   "Sandara",   "Ramuan",     350),
    ("Sandara",   "Eldoria",   "Kristal",    700),
    ("Frostheim", "Eldoria",   "Bulu",       250),
    ("Eldoria",   "Frostheim", "Gandum",     180),
    ("Frostheim", "Varheim",   "Es Abadi",   900),
    ("Eldoria",   "Varheim",   "Kain",       320),
    ("Sandara",   "Frostheim", "Pasir Emas", 430),
)


isekaiTrade(data)
            

def Aliansi(x:dict):
    if "koala" not in x:
        print("Koala Tidak Ada")
        return
    daftar_set = [set(aliansi) for aliansi in x.values()]
    pihak_netral =  set.intersection(*daftar_set)
    koala_murni = set(x["koala"])
    for negara, aliansi in x.items():
        if negara != "koala":
            koala_murni -= set(aliansi)
    str_netral = ", ".join(list(pihak_netral)) if pihak_netral else "-"
    str_murni = ", ".join(list(koala_murni)) if koala_murni else "-"

    print(f"Pihak Netral: {str_netral}")
    print(f"Aliansi Koala Murni: {str_murni}")
    
# ===== Kalau Mau Coba =====
# Contoh = { 
#           "koala":["Singa","Laba-laba","Serigala"], 
#           "singa":["Singa","macan","Koala"], 
#           "buaya":["Singa","Buaya","Koala"] 
#           }
# Aliansi(Contoh)

# ===== Output =====
# Pihak Netral: Singa                                                               
# Aliansi Koala Murni: Serigala, Laba-laba


# gerbang.py

def pecahkan_gerbang(daftar_prasasti):
    semua_set = []
    for prasasti in daftar_prasasti:
        semua_set.append(set(prasasti))

    mantra_super = semua_set[0]
    for s in semua_set[1:]:
        mantra_super = mantra_super.intersection(s)

    gabungan_lain =set()
    for s in semua_set[1:]:
        gabungan_lain = gabungan_lain.union(s)

    mantra_ekslusif = semua_set[0].difference(gabungan_lain)
    mantra_super = sorted(mantra_super)
    mantra_ekslusif = sorted(mantra_ekslusif)

    if len(mantra_super) == 0:
        print("TIDAK ADA")
    else:
        print("".join(mantra_ekslusif))
        
    n = int(input())
    daftar_prasasti = []
    for i in range(n):
        mantra = input().split()
        daftar_prasasti.append(mantra)
    pecahkan_gerbang(daftar_prasasti)
        
