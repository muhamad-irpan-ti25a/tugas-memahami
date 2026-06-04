def estimasi_tiba(jarak_km, kondisi_cuaca):
    waktu = jarak_km * 3

    if kondisi_cuaca.lower() == "hujan":
        waktu += 10

    return waktu


hasil = estimasi_tiba(8, "hujan")
print("Estimasi waktu:", hasil, "menit")