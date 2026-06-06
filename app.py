import streamlit as st
import chromadb
import ollama

st.set_page_config(page_title="KFC RAG Chatbot", page_icon="🍗")

st.title("Chatbot LLM + RAG dla menu KFC")
st.write("Porównanie odpowiedzi modelu bez bazy wiedzy i z bazą wektorową.")

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(name="kfc_menu")

question = st.text_input("Zadaj pytanie o menu KFC:")

def ask_llm(prompt):
    response = ollama.chat(
        model="gemma3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response["message"]["content"]

def get_context(query):
    query_embedding = ollama.embeddings(
        model="nomic-embed-text",
        prompt=query
    )["embedding"]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    return "\n\n".join(results["documents"][0])

if question:
    st.subheader("1. Odpowiedź modelu bez RAG")
    raw_answer = ask_llm(question)
    st.write(raw_answer)

    st.subheader("2. Odpowiedź modelu z RAG")

    context = get_context(question)

    rag_prompt = f"""
    Odpowiedz na pytanie użytkownika wyłącznie na podstawie poniższego kontekstu.
    Jeśli nie ma informacji w kontekście, napisz: "Nie mam tej informacji w bazie wiedzy."

    KONTEKST:
    {context}

    PYTANIE:
    {question}
    """

    rag_answer = ask_llm(rag_prompt)

    st.write(rag_answer)

    with st.expander("Pokaż znaleziony kontekst z bazy wektorowej"):
        st.write(context)