import json
import chromadb
import ollama

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(name="kfc_menu")

with open("data/kfc_menu.json", "r", encoding="utf-8") as file:
    data = json.load(file)

items = data["items"]

for i, item in enumerate(items):
    name_pl = item["name"].get("pl", "")
    name_en = item["name"].get("en", "")
    nutrition = item.get("nutrition", {})
    allergens_present = item.get("allergens_present", [])

    text = f"""
    Nazwa produktu PL: {name_pl}
    Nazwa produktu EN: {name_en}
    Kategoria: {item.get("category", "")}

    Porcja: {nutrition.get("portion_g")} g
    Kalorie na porcję: {nutrition.get("energy_kcal_per_portion")} kcal
    Kalorie na 100 g: {nutrition.get("energy_kcal_per_100g")} kcal
    Białko na porcję: {nutrition.get("protein_g_per_portion")} g
    Tłuszcz na porcję: {nutrition.get("fat_g_per_portion")} g
    Węglowodany na porcję: {nutrition.get("carbohydrates_g_per_portion")} g
    Cukry na porcję: {nutrition.get("sugars_g_per_portion")} g
    Sól na porcję: {nutrition.get("salt_g_per_portion")} g

    Alergeny: {", ".join(allergens_present) if allergens_present else "brak danych"}
    """

    embedding = ollama.embeddings(
        model="nomic-embed-text",
        prompt=text
    )["embedding"]

    collection.add(
        ids=[str(i)],
        documents=[text],
        embeddings=[embedding],
        metadatas=[
            {
                "id": item.get("id", str(i)),
                "name_pl": name_pl,
                "category": item.get("category", "")
            }
        ]
    )

print(f"Baza wektorowa została utworzona. Dodano produktów: {len(items)}")