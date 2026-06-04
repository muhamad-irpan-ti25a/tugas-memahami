def buat_username(nama_lengkap, tahun_lahir):
    nama_depan = nama_lengkap.split()[0].lower()
    dua_angka = str(tahun_lahir)[-2:]

    username = nama_depan + dua_angka

    return username


hasil = buat_username("Budi Santoso", 1998)
print(hasil)