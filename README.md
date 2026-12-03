# Kalkulator Interaktif

Proyek Praktikum 8 ini bertujuan membuat kalkulator Python yang bisa digunakan lewat terminal.

## Cara menjalankan

Dari folder proyek, jalankan:

```powershell
python kalkulator.py
```

Pilih nomor menu, lalu tekan Enter. Untuk operasi hitung, masukkan dua angka saat diminta.

| Pilihan | Fungsi |
| --- | --- |
| 1 | Tambah |
| 2 | Kurang |
| 3 | Kali |
| 4 | Bagi |
| 5 | Tampilkan riwayat perhitungan |
| 0 | Keluar |

Riwayat hanya mencatat operasi yang berhasil, sesuai urutan. Input bukan angka dan percobaan membagi dengan nol tidak dicatat. Riwayat tidak disimpan setelah program ditutup.

## Cara menjalankan tes

Dari folder proyek yang sama, jalankan:

```powershell
python -m unittest -v test_kalkulator
```

Jika semua tes lulus, hasilnya diakhiri dengan `OK`.
