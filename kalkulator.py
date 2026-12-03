def main():
    operasi = {"1": "Tambah", "2": "Kurang", "3": "Kali", "4": "Bagi"}

    while True:
        print("\nMenu Kalkulator")
        for nomor, nama in operasi.items():
            print(f"{nomor}. {nama}")
        print("0. Keluar")

        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Sampai jumpa!")
            return

        if pilihan not in operasi:
            print("Pilihan tidak valid. Masukkan angka 0 sampai 4.")
            continue

        try:
            pertama = float(input("Angka pertama: "))
            kedua = float(input("Angka kedua: "))
        except ValueError:
            print("Masukkan angka yang valid.")
            continue

        if pilihan == "1":
            hasil = pertama + kedua
        elif pilihan == "2":
            hasil = pertama - kedua
        elif pilihan == "3":
            hasil = pertama * kedua
        else:
            if kedua == 0:
                print("Tidak bisa membagi dengan nol.")
                continue
            hasil = pertama / kedua

        print(f"Hasil: {hasil:g}")

if __name__ == "__main__":
    main()