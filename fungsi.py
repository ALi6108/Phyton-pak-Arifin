def hitung_persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling


p = 10
l = 5
luas, keliling = hitung_persegi_panjang(p, l)
print(f"\nLuas: {luas}, Keliling: {keliling}")