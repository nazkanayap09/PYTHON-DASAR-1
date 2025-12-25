def sapa(nama):
    print("halo " + nama)
    print("jangan lupa belajar")

sapa("luffy")

def luas_persegi_panjang(panjang, lebar):
    print("panjang=", panjang)
    print("lebar=", lebar)
    print("luas_persegi_panjang=", panjang * lebar)
luas_persegi_panjang(10,3)

nilai_siswa = [80,78,95,74.82,94,96,87]
jumlah_nilai = sum(nilai_siswa)
banyak_nilai = len(nilai_siswa)
rata_rata = jumlah_nilai/banyak_nilai
print(f"rata-rata nilai siswa adalah : {rata_rata}")

nama_buah = ["strawberry","apel","melon","mangga"]
print(nama_buah[3])

def sapa():
    print("Selamat belajar")
sapa()

def salam(nama):
    print("Selamat belajar",nama)
 

def keliling_luas_persegipanjang(panjang,lebar):
    return 2*panjang + lebar
hasilkeliling= keliling_luas_persegipanjang(10,8)  
print("keliling persegi panjang:",hasilkeliling)

def keliling_luas_persegipanjang(panjang,lebar):
    return panjang*lebar
hasilluas= keliling_luas_persegipanjang(10,8)  
print("Luas persegi panjang:",hasilluas)















