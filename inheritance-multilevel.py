# LEVEL 1: KENDARAAN
# (kelas dasar paling umum)
class Kendaraan:
    def __init__(self, jenis_kendaraan, kapasitas_penumpang, cara_bergerak):
        self.jenis_kendaraan = jenis_kendaraan
        # contoh: darat, laut, udara

        self.kapasitas_penumpang = kapasitas_penumpang
        # jumlah orang yang bisa diangkut

        self.cara_bergerak = cara_bergerak
        # roda / mesin / listrik

    def info_kendaraan(self):
        return (
            f"Jenis: {self.jenis_kendaraan}, "
            f"Kapasitas: {self.kapasitas_penumpang}, "
            f"Cara Bergerak: {self.cara_bergerak}"
        )
# LEVEL 2: MOBIL
# (turunan dari Kendaraan)
class Mobil(Kendaraan):
    def __init__(self, jenis_kendaraan, kapasitas_penumpang, cara_bergerak,
                 jumlah_pintu, jenis_mesin, kecepatan_maks):
        super().__init__(jenis_kendaraan, kapasitas_penumpang, cara_bergerak)
        # mewarisi semua atribut Kendaraan

        self.jumlah_pintu = jumlah_pintu
        self.jenis_mesin = jenis_mesin
        self.kecepatan_maks = kecepatan_maks

    def info_mobil(self):
        return (
            f"{self.info_kendaraan()}, "
            f"Pintu: {self.jumlah_pintu}, "
            f"Mesin: {self.jenis_mesin}, "
            f"Kecepatan Maks: {self.kecepatan_maks} km/jam"
        )
# LEVEL 3: MOBIL SPORT
# (turunan dari Mobil)
class MobilSport(Mobil):
    def __init__(self, jenis_kendaraan, kapasitas_penumpang, cara_bergerak,
                 jumlah_pintu, jenis_mesin, kecepatan_maks,
                 mode_sport, kontrol_aerodinamis, akselerasi_0_100):
        super().__init__(
            jenis_kendaraan,
            kapasitas_penumpang,
            cara_bergerak,
            jumlah_pintu,
            jenis_mesin,
            kecepatan_maks
        )
        # mewarisi seluruh atribut Mobil + Kendaraan

        self.mode_sport = mode_sport
        self.kontrol_aerodinamis = kontrol_aerodinamis
        self.akselerasi_0_100 = akselerasi_0_100

    def info_mobil_sport(self):
        return (
            f"{self.info_mobil()}, "
            f"Mode Sport: {self.mode_sport}, "
            f"Aerodinamis: {self.kontrol_aerodinamis}, "
            f"0-100 km/jam: {self.akselerasi_0_100} detik"
        )
# LEVEL 4: FERRARI
# (cucu: MobilSport  Mobil  Kendaraan)              
class Ferrari(MobilSport):
    def __init__(self, jenis_kendaraan, kapasitas_penumpang, cara_bergerak,
                 jumlah_pintu, jenis_mesin, kecepatan_maks,
                 mode_sport, kontrol_aerodinamis, akselerasi_0_100,
                 model_ferrari, harga, suara_knalpot_khas):
        super().__init__(
            jenis_kendaraan,
            kapasitas_penumpang,
            cara_bergerak,
            jumlah_pintu,
            jenis_mesin,
            kecepatan_maks,
            mode_sport,
            kontrol_aerodinamis,
            akselerasi_0_100
        )
        # mewarisi atribut dari 3 level di atas

        self.model_ferrari = model_ferrari
        self.harga = harga
        self.suara_knalpot_khas = suara_knalpot_khas

    def info_ferrari(self):
        return (
            f"{self.info_mobil_sport()}, "
            f"Model: {self.model_ferrari}, "
            f"Harga: Rp{self.harga}, "
            f"Suara Knalpot: {self.suara_knalpot_khas}"
        )   

# --- Contoh Penggunaan Kelas Ferrari ---
ferrari1 = Ferrari(
    jenis_kendaraan="Darat",
    kapasitas_penumpang=2,
    cara_bergerak="Mesin Bensin",
    jumlah_pintu=2,
    jenis_mesin="V8",
    kecepatan_maks=340,
    mode_sport=True,
    kontrol_aerodinamis="Aktif",
    akselerasi_0_100=2.9,
    model_ferrari="Ferrari F8",
    harga=4500000000,
    suara_knalpot_khas="Raungan khas Ferrari"
)

print(ferrari1.info_ferrari()) 

print(isinstance(ferrari1, Kendaraan))      # True
print(isinstance(ferrari1, Mobil))          # True
print(isinstance(ferrari1, MobilSport))     # True              
print(isinstance(ferrari1, Ferrari))        # True