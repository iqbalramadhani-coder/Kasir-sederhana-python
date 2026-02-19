# 1. Meminta input nama pembeli
nama = input("Masukkan nama pembeli: ")

# 2. Meminta input total belanja (menggunakan float agar bisa angka desimal)
total_belanja = float(input("Masukkan total belanja: "))

# 3. Meminta input status member (diubah ke huruf kecil agar aman)
status_member = input("Apakah member? (ya/tidak): ").lower()

# 4 & 5. Logika perhitungan diskon
if status_member == "ya":
    # jika member, dapat diskon 40%
    diskon = 0.4 * total_belanja
    total_bayar = total_belanja - diskon
    print(f"selamat {nama}, Anda mendapat diskon 40%!")
else:
    # jika bukan member, tidak ada diskon
    total_bayar = total_belanja
    print("halo {nama}, total bayar Anda harga normal,")

# 6. Menampilkan total yang harus di bayar (2 angka di belakang koma)
print(f"Total yang harus dibayar: Rp {total_bayar: .2f}")    