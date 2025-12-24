# program luas lingkaran
print("\n===Luas lingkaran===")
r=float(input("Masukkan jari-jari lingkaran;"))
luas_lingkaran=3.14*r*r
print(f"Luas lingkaran dengan jari-jari{r}adalah{luas_lingkaran:.2f}")
# program luas layang layang
print("\n===Luas layang layang===")
d1=float(input("Masukkan diagonal 1:"))
d2=float(input("Masukkan diagonal 2:"))
luas_layangan=1/2*d1*d2
print (f"luas layang-layang dengan d1={d1} dan d2={d2}adalah{luas_layangan:.2f}")
# program kategori usia
print("\n===Kategori Usia===")
nama=input("Masukkan nama:")
usia=int(input("Masukkan umur:"))

if usia <6:
   kategori="Balita"
elif usia <13:
   kategori="Anak-anak"
elif usia <18:
   kategori= "Remaja"
elif usia <60:
   kategori= "Dewasa"
else: 
   kategori= "Lansia"

   print(f"{nama} usia{usia} termasuk kategori {kategori}")
