# Laboratorium 3: Rejestr kursów

Program konsolowy w Pythonie umożliwia przeglądanie kursów, zarządzanie zapisami i porównywanie list studentów. Na starcie zawiera trzy kursy i pięciu różnych studentów. Zmiany obowiązują tylko do zamknięcia programu.

## Uruchomienie

Wymagany jest Python 3; nie trzeba instalować dodatkowych bibliotek. Rozpakuj projekt, otwórz folder `rejestr-kursow` w VS Code i uruchom w terminalu:

```powershell
py main.py
```

Jeśli polecenie `py` nie działa, użyj `python main.py` albo `python3 main.py`, zależnie od instalacji.

## Obsługa

1. Wyświetl kursy i liczbę zapisanych studentów.
2. Dodaj studenta do kursu.
3. Usuń studenta z kursu.
4. Wyświetl kursy wskazanego studenta.
5. Wyświetl studentów zapisanych na oba wskazane kursy.
6. Wyświetl studentów zapisanych na dokładnie jeden ze wskazanych kursów.
7. Zakończ program.

Identyfikator studenta to dodatnia liczba całkowita zapisana cyframi `0–9`. Nazwy kursów można wpisywać niezależnie od wielkości liter. Porównanie wymaga dwóch różnych istniejących kursów. Po każdej operacji program wraca do menu.

## Dlaczego słownik i zbiory?

Słownik `dict` przypisuje nazwie kursu zbiór identyfikatorów; do zapisów można sięgnąć bezpośrednio przez nazwę. Zbiór `set` nie przechowuje duplikatów, a operator `in` sprawdza, czy student jest zapisany. Lista dopuszczałaby powtórzenia i wymagałaby dodatkowej kontroli. Część wspólna (`&`) wyznacza osoby zapisane na oba kursy, a różnica symetryczna (`^`) zwraca osoby zapisane na dokładnie jeden. Identyfikatory są sortowane tylko przed wyświetleniem.

## Testy

```powershell
py -m unittest -v
```

Testy sprawdzają m.in. duplikaty, usuwanie niezapisanego studenta, błędny kurs i ID, pusty kurs oraz porównanie kursów ze wspólnymi zapisami i bez nich. Dla początkowych danych porównanie kursów `Python` i `Bazy danych` daje `102` dla opcji 5 oraz `101, 103, 104` dla opcji 6.

## Historia Git

Archiwum zawiera katalog `.git`. Aby zobaczyć kolejne etapy pracy, wykonaj w folderze projektu:

```powershell
git log --oneline --reverse
```

Jeśli chcesz wysłać projekt na GitHub z zachowaniem historii, utwórz puste repozytorium (bez automatycznego README), a następnie użyj `git remote add origin <adres-repozytorium>` i `git push -u origin main`.
