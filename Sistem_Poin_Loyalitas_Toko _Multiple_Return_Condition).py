def hitungpoinbelanja(total_transaksi, status_member):
    if status_member == False:
        return 0

    poin = total_transaksi // 20000
    return poin


hasil = hitungpoinbelanja(250000, True)

print("Jumlah poin:", hasil)