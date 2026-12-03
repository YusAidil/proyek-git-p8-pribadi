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

        if pilihan in ("1", "2"):
            try:
                pertama = float(input("Angka pertama: "))
                kedua = float(input("Angka kedua: "))
            except ValueError:
                print("Masukkan angka yang valid.")
                continue

            hasil = pertama + kedua if pilihan == "1" else pertama - kedua
            print(f"Hasil: {hasil:g}")

        elif pilihan in operasi:
            print(f"Kamu memilih {operasi[pilihan]}.")
        else:
            print("Pilihan tidak valid. Masukkan angka 0 sampai 4.")

if __name__ == "__main__":
    main()