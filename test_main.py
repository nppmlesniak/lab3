"""Testy rejestru kursów uruchamiane przez unittest."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from main import main, utworz_rejestr


class TestRejestrKursow(unittest.TestCase):
    def uruchom_menu(self, *polecenia):
        wynik = io.StringIO()
        with patch("builtins.input", side_effect=[*polecenia, "7"]):
            with redirect_stdout(wynik):
                main()
        self.assertIn("Do zobaczenia!", wynik.getvalue())
        return wynik.getvalue()

    def test_dane_i_liczba_zapisanych(self):
        kursy = utworz_rejestr()
        self.assertEqual(len(kursy), 3)
        self.assertEqual(len(set().union(*kursy.values())), 5)
        wynik = self.uruchom_menu("1")
        for wiersz in ("Python: 3", "Bazy danych: 2", "Sieci: 3"):
            self.assertIn(wiersz, wynik)

    def test_duplikat_nie_zwieksza_liczby_zapisanych(self):
        wynik = self.uruchom_menu("2", "  pYTHON ", "101", "1")
        self.assertIn("jest już zapisany", wynik)
        self.assertIn("Python: 3", wynik)

    def test_dodanie_usuniecie_i_wyszukiwanie(self):
        wynik = self.uruchom_menu("2", "Python", "106", "4", "106",
                                 "3", "Python", "106", "4", "106")
        self.assertIn("Dodano studenta 106", wynik)
        self.assertIn("Kursy studenta 106: Python", wynik)
        self.assertIn("Usunięto studenta 106", wynik)
        self.assertIn("Student 106 nie jest zapisany na żaden kurs", wynik)

    def test_usuniecie_niezapisanego_studenta(self):
        wynik = self.uruchom_menu("3", "Sieci", "999", "1")
        self.assertIn("Student 999 nie jest zapisany na kurs Sieci", wynik)
        self.assertIn("Sieci: 3", wynik)

    def test_bledny_kurs_i_opcja_menu(self):
        wynik = self.uruchom_menu("9", "2", "Java", "5", "Python", "Java", "1")
        self.assertIn("Nieprawidłowa opcja", wynik)
        self.assertEqual(wynik.count("Nie ma kursu o podanej nazwie."), 2)
        self.assertIn("Python: 3", wynik)

    def test_bledne_id(self):
        for wpis in ("abc", "", "0", "-1", "12.5", "1_02", "+102"):
            with self.subTest(wpis=wpis):
                wynik = self.uruchom_menu("2", "Python", wpis, "1")
                self.assertIn("Nieprawidłowy identyfikator", wynik)
                self.assertIn("Python: 3", wynik)

    def test_czesc_wspolna_i_roznica_symetryczna(self):
        wynik = self.uruchom_menu("5", "Python", "Bazy danych",
                                 "6", "Python", "Bazy danych")
        self.assertIn("Studenci zapisani na oba kursy: 102", wynik)
        self.assertIn("Studenci zapisani na dokładnie jeden kurs: 101, 103, 104", wynik)

    def test_dwa_niepuste_kursy_bez_wspolnych_studentow(self):
        wynik = self.uruchom_menu("3", "Python", "102", "5", "Python", "Bazy danych")
        self.assertIn("Studenci zapisani na oba kursy: brak", wynik)

    def test_pusty_kurs(self):
        wynik = self.uruchom_menu("3", "Bazy danych", "102", "3", "Bazy danych", "104",
                                 "1", "5", "Python", "Bazy danych",
                                 "6", "Python", "Bazy danych")
        self.assertIn("Bazy danych: 0", wynik)
        self.assertIn("Studenci zapisani na oba kursy: brak", wynik)
        self.assertIn("Studenci zapisani na dokładnie jeden kurs: 101, 102, 103", wynik)

    def test_porownanie_tego_samego_kursu(self):
        wynik = self.uruchom_menu("6", "Sieci", "sieci")
        self.assertIn("Wybierz dwa różne kursy", wynik)


if __name__ == "__main__":
    unittest.main()
