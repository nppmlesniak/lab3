def utworz_rejestr():
    # slownik pozwala odszukac zapisy po nazwie kursu.
    # zbior przechowuje kazde ID tylko raz i umozliwia uzycie operatorow & oraz ^.
    # lista dopuszczalaby duplikaty, wiec trzebabyloby sprawdzac je recznie.
    return {
        "Python": {101, 102, 103},
        "Bazy danych": {102, 104},
        "Sieci": {101, 104, 105},
    }

def wyswietl_kursy(kursy):
    print("Kursy i liczba zapisanych studentow:")
    for nazwa, studenci in kursy.items():
        print(f"- {nazwa}: {len(studenci)}")

def odczytaj_kurs(kursy, komunikat="Podaj nazwe kursu: "):
    wpis = input(komunikat).strip().casefold()
    for nazwa in kursy:
        if nazwa.casefold() == wpis:
            return nazwa
    print("Nie ma kursu o podanej nazwie")
    return None

def odczytaj_id():
    wpis = input("Podaj identyfikator studenta: ").strip()
    try:
        if wpis.isascii() and wpis.isdecimal():
            identyfikator = int(wpis)
            if identyfikator > 0:
                return identyfikator
    except ValueError:
        pass
    print("Nieprawidlowy identyfikator")
    return None

def dodaj_studenta(kursy, nazwa, identyfikator):
    studenci = kursy[nazwa]
    if identyfikator in studenci:
        print(f"Student {identyfikator} jest już zapisany na kurs {nazwa}")
    else:
        studenci.add(identyfikator)
        print(f"Dodano studenta {identyfikator} do kursu {nazwa}")


def usun_studenta(kursy, nazwa, identyfikator):
    studenci = kursy[nazwa]
    if identyfikator not in studenci:
        print(f"Student {identyfikator} nie jest zapisany na kurs {nazwa}.")
    else:
        studenci.remove(identyfikator)
        print(f"Usunieto studenta {identyfikator} z kursu {nazwa}")


def wyswietl_kursy_studenta(kursy, identyfikator):
    nazwy = [nazwa for nazwa, studenci in kursy.items() if identyfikator in studenci]
    if nazwy:
        print(f"Kursy studenta {identyfikator}: {', '.join(nazwy)}")
    else:
        print(f"Student {identyfikator} nie jest zapisany na zaden kurs")


def porownaj_kursy(kursy, pierwszy, drugi, czy_wspolni):
    if czy_wspolni:
        wynik = kursy[pierwszy] & kursy[drugi]  # czesc wspolna zbiorow
        etykieta = "Studenci zapisani na oba kursy"
    else:
        wynik = kursy[pierwszy] ^ kursy[drugi]  # roznica symetryczna zbiorow
        etykieta = "Studenci zapisani na dokladnie jeden kurs"
    tekst = ", ".join(str(identyfikator) for identyfikator in sorted(wynik))
    print(f"{etykieta}: {tekst or 'brak'}")


MENU = """
=== Rejestr kursow ===
1. Wyswietl kursy i liczbe zapisanych studentow
2. Dodaj studenta do kursu
3. Usun studenta z kursu
4. Wyswietl kursy wybranego studenta
5. Wyswietl studentow zapisanych na oba kursy
6. Wyswietl studentow zapisanych na dokladnie jeden kurs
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
                pierwszy = odczytaj_kurs(kursy, "Podaj nazwe pierwszego kursu: ")
                if pierwszy is None:
                    continue
                drugi = odczytaj_kurs(kursy, "Podaj nazwe drugiego kursu: ")
                if drugi is None:
                    continue
                if pierwszy == drugi:
                    print("Wybierz dwa rozne kursy.")
                    continue
                porownaj_kursy(kursy, pierwszy, drugi, czy_wspolni=(wybor == "5"))
            elif wybor == "7":
                break
            else:
                print("Nieprawidłowa opcja. Wybierz liczbę od 1 do 7.")
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == "__main__":
    main()
