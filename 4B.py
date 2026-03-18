#=====================================================================#
#1.Buatlah sebuah program yang meminta dua angka. Jumlahkan kedua angka tersebut dan tampilkan hasilnya. 
# Tangkap (catch) ValueError jika salah satu nilai input bukan angka, lalu tampilkan pesan kesalahan yang friendly. 
# Uji program dengan memasukkan dua angka dan kemudian dengan memasukkan beberapa teks.
#2.Bungkus kode program dari Latihan dan Tugas (4-a) 
# nomor 2 dalam perulangan while agar pengguna dapat terus memasukkan angka,
# meskipun mereka membuat kesalahan dan memasukkan teks sebagai pengganti angka.
#=====================================================================#
try:
    angka1 = float(input("Masukkan angka pertama: "))
    angka2 = float(input("Masukkan angka kedua: "))

    hasil = angka1 + angka2

    print("Hasil penjumlahan adalah:", hasil)

except ValueError:
    print("Terjadi kesalahan! Input harus berupa angka.")



#=====================================================================#
while True:
    try:
        angka1 = float(input("Masukkan angka pertama: "))
        angka2 = float(input("Masukkan angka kedua: "))

        hasil = angka1 + angka2

        print("Hasil penjumlahan:", hasil)

    except ValueError:
        print("Input tidak valid. Harap masukkan angka saja.")