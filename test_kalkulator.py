import unittest
from io import StringIO
from unittest.mock import patch

from kalkulator import main


class TesKalkulator(unittest.TestCase):
    def test_tambah_desimal(self):
        with patch("builtins.input", side_effect=["1", "1.5", "2.25", "0"]):
            with patch("sys.stdout", new_callable=StringIO) as keluaran:
                main()

        self.assertIn("Hasil: 3.75", keluaran.getvalue().splitlines())

    def test_bagi_pecahan(self):
        with patch("builtins.input", side_effect=["4", "7", "2", "0"]):
            with patch("sys.stdout", new_callable=StringIO) as keluaran:
                main()

        self.assertIn("Hasil: 3.5", keluaran.getvalue().splitlines())

    def test_input_tidak_valid_lalu_tambah(self):
        masukan = ["1", "abc", "1", "2", "3", "0"]
        with patch("builtins.input", side_effect=masukan):
            with patch("sys.stdout", new_callable=StringIO) as keluaran:
                main()

        baris = keluaran.getvalue().splitlines()
        pesan = "Masukkan angka yang valid."
        hasil = "Hasil: 5"

        self.assertIn(pesan, baris)
        self.assertIn(hasil, baris)
        self.assertLess(baris.index(pesan), baris.index(hasil))