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