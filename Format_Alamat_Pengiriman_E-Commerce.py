def format_alamat(jalan, kota, provinsi, kode_pos):
    alamat = f"Jalan: {jalan}, Kota: {kota}, {provinsi} ({kode_pos})"
    return alamat


hasil = format_alamat(
    "Jl. Merdeka No.10",
    "Bandung",
    "Jawa Barat",
    "40123"
)

print(hasil)