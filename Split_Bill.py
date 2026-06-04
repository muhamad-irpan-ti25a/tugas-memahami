def hitung_patungan(total_nota, jumlah_orang, persen_tips):
    total_setelah_tips = total_nota + (total_nota * persen_tips / 100)
    bayar_per_orang = total_setelah_tips / jumlah_orang
    return bayar_per_orang


hasil = hitung_patungan(300000, 4, 10)
print("Bayar per orang:", hasil)