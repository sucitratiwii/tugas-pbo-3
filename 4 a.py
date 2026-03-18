# 1. Tulis program yang meminta pengguna untuk memasukkan nama mereka. 
# Ketika mereka merespons, tulis nama mereka ke dalam file bernama guest.txt.
# 2. Tulis perulangan while yang meminta pengguna untuk memasukkan nama mereka. 
# Kumpulkan semua nama yang dimasukkan, lalu tulis nama-nama ini ke dalam file bernama guest_book.txt. 
# Pastikan setiap entri muncul di baris baru dalam file.


# 1. Meminta nama pengguna
name = input("Masukkan nama anda: ")

# Menyimpan nama ke dalam file guest.txt
with open("guest.txt", "w") as file:
    file.write(name)

print("Nama berhasil disimpan ke guest.txt")
# ===========================================
print("\nMasukkan nama pengguna lain (ketik 'q' untuk berhenti)")

while True:
    name = input("Masukkan nama: ")

    if name == "q":
        break

    with open("guest_book.txt", "a") as file:
        file.write(name + "\n")

print("Semua nama telah disimpan di guest_book.txt")


# ===========================================
# Menampilkan isi guest.txt

print("\nIsi file guest.txt:")
with open("guest.txt", "r") as file:
    print(file.read())


# Menampilkan isi guest_book.txt
print("Isi file guest_book.txt:")
with open("guest_book.txt", "r") as file:
    print(file.read())