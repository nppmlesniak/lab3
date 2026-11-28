"""Laboratorium 3: konsolowy rejestr zapisów na kursy."""


def utworz_rejestr():
    # Słownik pozwala odszukać zapisy po nazwie kursu.
    # Zbiór przechowuje każde ID tylko raz i umożliwia użycie & oraz ^.
    # Lista dopuszczałaby duplikaty, więc trzeba byłoby sprawdzać je ręcznie.
    return {
        "Python": {101, 102, 103},
        "Bazy danych": {102, 104},
        "Sieci": {101, 104, 105},
    }


def wyswietl_kursy(kursy):
    print("Kursy i liczba zapisanych studentów:")
    for nazwa, studenci in kursy.items():
        print(f"- {nazwa}: {len(studenci)}")


def odczytaj_kurs(kursy, komunikat="Podaj nazwę kursu: "):
    wpis = input(komunikat).strip().casefold()
    for nazwa in kursy:
        if nazwa.casefold() == wpis:
            return nazwa
    print("Nie ma kursu o podanej nazwie.")
    return None


def odczytaj_id():
    wpis = input("Podaj identyfikator studenta: ").strip()
    try:
        if wpis.isascii() and wpis.isdecimal():
            identyfikator = int(wpis)
            if identyfikator > 0:
                return identyfikator
    except ValueError:
        # Python może odrzucić konwersję bardzo długiego ciągu cyfr.
        pass
    print("Nieprawidłowy identyfikator. Podaj dodatnią liczbę całkowitą.")
    return None


def dodaj_studenta(kursy, nazwa, identyfikator):
    studenci = kursy[nazwa]
    if identyfikator in studenci:
        print(f"Student {identyfikator} jest już zapisany na kurs {nazwa}.")
    else:
        studenci.add(identyfikator)
        print(f"Dodano studenta {identyfikator} do kursu {nazwa}.")


def usun_studenta(kursy, nazwa, identyfikator):
    studenci = kursy[nazwa]
    if identyfikator not in studenci:
        print(f"Student {identyfikator} nie jest zapisany na kurs {nazwa}.")
    else:
        studenci.remove(identyfikator)
        print(f"Usunięto studenta {identyfikator} z kursu {nazwa}.")


def wyswietl_kursy_studenta(kursy, identyfikator):
    nazwy = [nazwa for nazwa, studenci in kursy.items() if identyfikator in studenci]
    if nazwy:
        print(f"Kursy studenta {identyfikator}: {', '.join(nazwy)}")
    else:
        print(f"Student {identyfikator} nie jest zapisany na żaden kurs.")


def porownaj_kursy(kursy, pierwszy, drugi, czy_wspolni):
    if czy_wspolni:
        wynik = kursy[pierwszy] & kursy[drugi]  # Część wspólna.
        etykieta = "Studenci zapisani na oba kursy"
    else:
        wynik = kursy[pierwszy] ^ kursy[drugi]  # Różnica symetryczna.
        etykieta = "Studenci zapisani na dokładnie jeden kurs"
    tekst = ", ".join(str(identyfikator) for identyfikator in sorted(wynik))
    print(f"{etykieta}: {tekst or 'brak'}")


MENU = """
=== Rejestr kursów ===
1. Wyświetl kursy i liczbę zapisanych studentów
2. Dodaj studenta do kursu
3. Usuń studenta z kursu
4. Wyświetl kursy wybranego studenta
5. Wyświetl studentów zapisanych na oba kursy
6. Wyświetl studentów zapisanych na dokładnie jeden kurs
7. Zakończ program"""


def main():
    kursy = utworz_rejestr()
    while True:
        try:
            print(MENU)
            wybor = input("Wybierz opcję: ").strip()
            if wybor == "1":
                wyswietl_kursy(kursy)
            elif wybor in ("2", "3"):
                nazwa = odczytaj_kurs(kursy)
                if nazwa is None:
                    continue
                identyfikator = odczytaj_id()
                if identyfikator is not None:
                    operacja = dodaj_studenta if wybor == "2" else usun_studenta
                    operacja(kursy, nazwa, identyfikator)
            elif wybor == "4":
                identyfikator = odczytaj_id()
                if identyfikator is not None:
                    wyswietl_kursy_studenta(kursy, identyfikator)
            elif wybor in ("5", "6"):
                pierwszy = odczytaj_kurs(kursy, "Podaj nazwę pierwszego kursu: ")
                if pierwszy is None:
                    continue
                drugi = odczytaj_kurs(kursy, "Podaj nazwę drugiego kursu: ")
                if drugi is None:
                    continue
                if pierwszy == drugi:
                    print("Wybierz dwa różne kursy.")
                    continue
                porownaj_kursy(kursy, pierwszy, drugi, czy_wspolni=(wybor == "5"))
            elif wybor == "7":
                print("Do zobaczenia!")
                break
            else:
                print("Nieprawidłowa opcja. Wybierz liczbę od 1 do 7.")
        except (EOFError, KeyboardInterrupt):
            print("\nZakończono program.")
            break


if __name__ == "__main__":
    main()
