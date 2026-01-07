# 1. Class Buku
class Buku:
    def __init__(self, kode, judul, penulis, tersedia=True):
        self.kode = kode
        self.judul = judul
        self.penulis = penulis
        self.tersedia = tersedia

    def info(self):
        status = "Tersedia" if self.tersedia else "Dipinjam"
        return f"{self.kode} | {self.judul} | {self.penulis} | {status}"


# 2. List of object
daftar_buku = [
    Buku("001", "LAUT BERCERITA", "Leila S. Chudori", False),
    Buku("002", "BUMI MANUSIA", "Pramoedya Ananta Toer", True),
    Buku("003", "PULANG", "Tere Liye", True)
]


# 3. Tampilkan buku
def tampilkan_buku():
    print("\nDAFTAR BUKU")
    for buku in daftar_buku:
        print(buku.info())


# 4. Pinjam buku
def pinjam_buku():
    kode = input("\nMasukkan kode buku yang ingin dipinjam: ")
    for buku in daftar_buku:
        if buku.kode == kode:
            if buku.tersedia:
                buku.tersedia = False
                print(f"Buku '{buku.judul}' berhasil dipinjam")
            else:
                print("Buku sedang dipinjam")
            return
    print("Buku tidak ditemukan")

def mengembalikan_buku():
    kode = input("\nMasukkan kode buku yang ingin dikembalikan: ")
    for buku in daftar_buku:
        if buku.kode == kode:
            if not buku.tersedia:
                buku.tersedia = True
                print(f"Buku '{buku.judul}' berhasil dikembalikan")
            else:
                print("Buku sedang tersedia")
            return
    print("Buku tidak ditemukan")
    



# 5. Menu utama
def menu():
    while True:
        print("\n=== MENU PERPUSTAKAAN ===")
        print("1. Lihat daftar buku")
        print("2. Pinjam buku")
        print("3. Mengembalikan buku")
        print("4. Keluar")

        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            tampilkan_buku()
        elif pilihan == "2":
            pinjam_buku()
        elif pilihan == "3":
            mengembalikan_buku()
        elif pilihan == "4":
            print("Terima kasih telah menggunakan sistem perpustakaan")
            break
        else:
            print("Pilihan tidak valid")


# 6. Jalankan program
menu()