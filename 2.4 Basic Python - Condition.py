jumlah_penumpang = 13

if jumlah_penumpang > 10:
    print("Mobil akan berjalan")

if jumlah_penumpang < 10:
    print("Mobil menunggu penumpang lain")

print("Di luar condition")

score = 90

if score > 75:
    print('Lulus')
elif score < 10:
    print('Tidak Lulus')


kelas = 3

if kelas > 1:
    if score >= 85:
        print('Predikat A/Memuaskan')
    elif score >= 75:
        print('Predikat B/Bagus')
    else:
        print('Tidak Lulus')

else: 
    if score > 80:
        print('Lulus')
    else:
        print('Tidak Lulus')


num = float(input("Masukan angka: "))

if num >= 0:

    if num == 0:
        print("Nol")
    else: 
        print("Angka positif")