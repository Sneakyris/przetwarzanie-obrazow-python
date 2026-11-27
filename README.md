# Proste przetwarzanie obrazów z użyciem Python

Projekt wykonuje podstawowe operacje na obrazie rastrowym:

1. Pobiera obraz zdalnie z Wikimedia Commons przy użyciu `urllib`.
2. Wyświetla obraz oryginalny za pomocą `matplotlib`.
3. Zamienia obraz na skalę szarości i zmniejsza go o 50% w obu wymiarach.
4. Obraca obraz wynikowy o 90° zgodnie z ruchem wskazówek zegara.
5. Wyświetla przetworzony obraz.
6. Wypisuje macierz jasności pikseli w konsoli.

## Uruchomienie

Wymagany jest Python 3. Zainstaluj biblioteki:

```bash
python -m pip install -r requirements.txt
```

Następnie uruchom program:

```bash
python image_processing.py
```

Program wymaga połączenia z internetem, ponieważ pobiera przykładowy obraz podczas uruchomienia. Okno z obrazami można zamknąć, aby macierz pojawiła się w konsoli.

## Źródło obrazu

Evan-Amos, [Lemon-Whole-Split.jpg](https://commons.wikimedia.org/wiki/File:Lemon-Whole-Split.jpg), Wikimedia Commons, domena publiczna. Program pobiera miniaturę o szerokości 240 px.
