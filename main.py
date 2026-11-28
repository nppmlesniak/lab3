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
