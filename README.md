# Laboratorium 3: Rejestr kursów

Program konsolowy w Pythonie umożliwia przeglądanie kursów, zarządzanie zapisami i porównywanie list studentów. Na starcie zawiera trzy kursy i pięciu różnych studentów. Zmiany obowiązują tylko do zamknięcia programu.

## Uruchomienie

Wymagany jest Python 3; nie trzeba instalować dodatkowych bibliotek. Rozpakuj projekt, otwórz folder `rejestr-kursow` w VS Code i uruchom w terminalu:

```powershell
py main.py
```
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
