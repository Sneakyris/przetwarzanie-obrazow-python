"""Proste przetwarzanie obrazu: pobranie, skala szaro�ci, zmiana rozmiaru i obr�t."""

from urllib.request import Request, urlopen

import cv2
import matplotlib.pyplot as plt
import numpy as np


IMAGE_URL = (
    "https://upload.wikimedia.org/wikipedia/commons/thumb/"
    "c/c7/Lemon-Whole-Split.jpg/240px-Lemon-Whole-Split.jpg"
)


def download_image(url: str) -> np.ndarray:
    """Pobiera obraz z internetu i dekoduje go do tablicy OpenCV."""
    request = Request(url, headers={"User-Agent": "SimpleImageProcessingHomework/1.0"})
    with urlopen(request, timeout=20) as response:
        image_bytes = response.read()

    image = cv2.imdecode(np.frombuffer(image_bytes, dtype=np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError("Nie uda�o si� odczyta� pobranego obrazu.")
    return image


def main() -> None:
    # 1. Pobranie zdalnego obrazu; OpenCV wczytuje kolory w kolejno�ci BGR.
    original_bgr = download_image(IMAGE_URL)
    original_height, original_width = original_bgr.shape[:2]
    print(f"Oryginalny rozmiar: {original_width} x {original_height} px")

    # 2. Wy�wietlenie obrazu wej�ciowego.
    original_rgb = cv2.cvtColor(original_bgr, cv2.COLOR_BGR2RGB)
    plt.figure("Obraz oryginalny")
    plt.imshow(original_rgb)
    plt.title("Obraz oryginalny - Wikimedia Commons")
    plt.axis("off")

    # 3. Skala szaro�ci i zmniejszenie ka�dego wymiaru o 50%.
    grayscale = cv2.cvtColor(original_bgr, cv2.COLOR_BGR2GRAY)
    smaller = cv2.resize(
        grayscale,
        None,
        fx=0.5,
        fy=0.5,
        interpolation=cv2.INTER_AREA,
    )

    # 4. Obr�t o 90 stopni zgodnie z ruchem wskaz�wek zegara.
    result = cv2.rotate(smaller, cv2.ROTATE_90_CLOCKWISE)

    # 5. Wy�wietlenie obrazu wynikowego.
    plt.figure("Obraz wynikowy")
    plt.imshow(result, cmap="gray", vmin=0, vmax=255)
    plt.title("Wynik: skala szaro�ci, 50% rozmiaru, obr�t 90�")
    plt.axis("off")
    plt.show()

    # 6. Wypisanie macierzy jasno�ci pikseli (warto�ci od 0 do 255).
    print(f"Rozmiar macierzy wynikowej: {result.shape[0]} x {result.shape[1]} px")
    print("Macierz obrazu wynikowego (0 = czarny, 255 = bia�y):")
    np.set_printoptions(threshold=np.inf, linewidth=140)
    print(result)


if __name__ == "__main__":
    main()

