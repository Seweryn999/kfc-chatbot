import json
import chromadb
import ollama

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(name="kfc_menu")

with open("data/kfc_menu.json", "r", encoding="utf-8") as file:
    menu = json.load(file)

for i, item in enumerate(menu):
    text = f"""
    Nazwa: {item['name']}
    Kategoria: {item['category']}
    Opis: {item['description']}
    Cena: {item['price']}
    Alergeny: {item['allergens']}
    """

    embedding = ollama.embeddings(
        model="nomic-embed-text",
        prompt=text
    )["embedding"]

    collection.add(
        ids=[str(i)],
        documents=[text],
        embeddings=[embedding],
        metadatas=[{"name": item["name"]}]
    )

print("Baza wektorowa została utworzona.")