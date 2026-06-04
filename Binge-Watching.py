def konversi_menit(jumlah_episode, durasiperepisode):
    total_menit = jumlah_episode * durasiperepisode

    jam = total_menit // 60
    menit = total_menit % 60

    return jam, menit


jam, menit = konversi_menit(5, 45)

print("Jam :", jam)
print("Menit :", menit)