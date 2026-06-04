def hitunggajilembur(gaji_pokok, totaljamkerja):
    if totaljamkerja > 40:
        jam_lembur = totaljamkerja - 40
        uang_lembur = jam_lembur * 50000
        total_gaji = gaji_pokok + uang_lembur
    else:
        total_gaji = gaji_pokok

    return total_gaji


hasil = hitunggajilembur(3000000, 45)
print("Total gaji:", hasil)