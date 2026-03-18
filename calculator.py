# 1. Buatlah program kalkulator sederhana di Python beserta unit testing-nya menggunakan unittest
# Program kalkulator sederhana
def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        return "Error! Tidak bisa dibagi dengan nol"
    return a / b

# Program utama
if __name__ == "__main__":
    print("=== Kalkulator Sederhana ===")
   
    a = float(input("Masukkan angka pertama: "))
    b = float(input("Masukkan angka kedua: "))

    print("Pilih operasi:")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")

    pilihan = input("Masukkan pilihan (1/2/3/4): ")

    if pilihan == "1":
        print("Hasil:", tambah(a, b))
    elif pilihan == "2":
        print("Hasil:", kurang(a, b))
    elif pilihan == "3":
        print("Hasil:", kali(a, b))
    elif pilihan == "4":
        print("Hasil:", bagi(a, b))
    else:
        print("Pilihan tidak valid")