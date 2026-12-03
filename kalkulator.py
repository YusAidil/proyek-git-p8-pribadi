def main():
    operasi = {"1": "Tambah", "2": "Kurang", "3": "Kali", "4": "Bagi"}
    riwayat = []

    while True:
        print("\nMenu Kalkulator")
        for nomor, nama in operasi.items():
            print(f"{nomor}. {nama}")
        print("5. Riwayat")
        print("0. Keluar")

        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Sampai jumpa!")
            return

        if pilihan == "5":
            if riwayat:
                for catatan in riwayat:
                    print(catatan)
            else:
                print("Belum ada riwayat.")
            continue

        if pilihan not in operasi:
            print("Pilihan tidak valid. Masukkan angka 0 sampai 5.")
            continue

        try:
            pertama = float(input("Angka pertama: "))
            kedua = float(input("Angka kedua: "))
        except ValueError:
            print("Masukkan angka yang valid.")
            continue

        if pilihan == "1":
            simbol = "+"
            hasil = pertama + kedua
        elif pilihan == "2":
            simbol = "-"
            hasil = pertama - kedua
        elif pilihan == "3":
            simbol = "*"
            hasil = pertama * kedua
        else:
            if kedua == 0:
                print("Tidak bisa membagi dengan nol.")
                continue
            simbol = "/"
            hasil = pertama / kedua

        print(f"Hasil: {hasil:g}")
        riwayat.append(f"{pertama:g} {simbol} {kedua:g} = {hasil:g}")


if __name__ == "__main__":
    main()