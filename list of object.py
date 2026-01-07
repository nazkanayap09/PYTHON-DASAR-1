class buku:
    def __init__(self, kode, judul, penulis, tersedia=True):
        self.kode = kode
        self.judul = judul
        self.penulis = penulis
        self.tersedia = tersedia

daftar_buku= [
buku("001", "LAUT BERCERITA", "LEILA S. CHUDORI", False),
buku("002", "BUMI MANUSIA", "PRAMOEDYA ANANTA TOER", True),
buku("003", "PULANG", "TERE LIYE", True),
]

for buku in daftar_buku:
    print(f"Kode: {buku.kode}, Judul: {buku.judul}, Penulis: {buku.penulis}, Tersedia: {'Ya' if buku.tersedia else 'Tidak'}")

def info_buku(kode_buku):
    for buku in daftar_buku:
        if buku.kode == kode_buku:
            return f"Judul: {buku.judul}, Penulis: {buku.penulis}, Tersedia: {'Ya' if buku.tersedia else 'Tidak'}"
    return "Buku tidak ditemukan."