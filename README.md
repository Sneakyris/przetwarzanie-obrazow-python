# Proste przetwarzanie obraz�w z u�yciem Python

Projekt wykonuje podstawowe operacje na obrazie rastrowym:

1. Pobiera obraz zdalnie z Wikimedia Commons przy u�yciu `urllib`.
2. Wy�wietla obraz oryginalny za pomoc� `matplotlib`.
3. Zamienia obraz na skal� szaro�ci i zmniejsza go o 50% w obu wymiarach.
4. Obraca obraz wynikowy o 90� zgodnie z ruchem wskaz�wek zegara.
5. Wy�wietla przetworzony obraz.
6. Wypisuje macierz jasno�ci pikseli w konsoli.

## Uruchomienie

Wymagany jest Python 3. Zainstaluj biblioteki:

```bash
python -m pip install -r requirements.txt
```

Nast�pnie uruchom program:

```bash
python image_processing.py
```

Program wymaga po��czenia z internetem, poniewa� pobiera przyk�adowy obraz podczas uruchomienia. Okno z obrazami mo�na zamkn��, aby macierz pojawi�a si� w konsoli.

## �r�d�o obrazu

Evan-Amos, [Lemon-Whole-Split.jpg](https://commons.wikimedia.org/wiki/File:Lemon-Whole-Split.jpg), Wikimedia Commons, domena publiczna. Program pobiera miniatur� o szeroko�ci 240 px.

