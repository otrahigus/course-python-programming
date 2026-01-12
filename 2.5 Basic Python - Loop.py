i = 90

while (i < 100):

    j = 2
    print(i/j)
    while(j <= (i/j)):
        print('Loop dalam loop!')
        j = j + 1
        i = i + 1

print("Selamat Tinggal!")

# Break & Continue

for val in "String":

    if val == "i":
        break
    print(val)

for val in "String":

    if val == "i":
        continue
    print(val)

#BONUS: FOR ELSE

daftar_murid = ["Angga", "Mardadi", "Rowi"]

nama_murid= "Mardadi"

for nama in daftar_murid:

    if nama == nama_murid:
        print(nama)
        break
else: 
    print("Nama murid tidak ditemukan")