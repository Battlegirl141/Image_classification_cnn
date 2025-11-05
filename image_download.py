from ddgs import DDGS
import requests, os
from PIL import Image
from io import BytesIO

def download_images(query, limit, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    with DDGS() as ddgs:
        results = ddgs.images(query, max_results=limit)

        for i, result in enumerate(results):
            try:
                # 1️⃣ Lade das Bild
                response = requests.get(result["image"], timeout=10)
                if response.status_code != 200:
                    continue  # Kein Erfolg → überspringen

                # 2️⃣ Versuch, das Bild mit Pillow zu öffnen (vermeidet beschädigte Dateien)
                image = Image.open(BytesIO(response.content))
                image.verify()  # Prüft, ob das Bild intakt ist
                image = Image.open(BytesIO(response.content))  # Neu öffnen für spätere Nutzung

                # 3️⃣ Optional: Mindestgröße prüfen (vermeidet Thumbnails)
                if image.width < 100 or image.height < 100:
                    continue

                # 4️⃣ Wähle die passende Dateiendung
                ext = image.format.lower()
                if ext not in ["jpeg", "jpg", "png"]:
                    ext = "jpg"

                # 5️⃣ Speichere das Bild
                filepath = os.path.join(output_dir, f"{query}_{i}.{ext}")
                image.save(filepath)
                print(f"[OK] Gespeichert: {filepath}")

            except Exception as e:
                print(f"[ERROR] Fehler bei {query}_{i}: {e}")

# Beispielaufrufe
download_images("perfectly baked bread", 150, "Data/processed/train/good")
download_images("undercooked bread", 150, "Data/processed/train/underbaked")
download_images("burnt bread", 150, "Data/processed/train/overbaked")


