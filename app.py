import streamlit as st
import chromadb
import ollama

st.set_page_config(
    page_title="KFC RAG Chatbot",
    page_icon="🍗",
    layout="wide"
)

st.title("KFC RAG Chatbot")
st.write(
    "Projekt pokazuje różnicę między zwykłym modelem LLM a modelem wspieranym przez RAG i bazę wektorową."
)

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection(name="kfc_menu")


def ask_llm(prompt):
    response = ollama.chat(
        model="gemma3",
        messages=[
            {
                "role": "system",
                "content": "Odpowiadaj krótko, konkretnie i po polsku."
            },
            {
                "role": "user",
                "content": prompt
            }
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

    documents = results["documents"][0]
    return "\n\n".join(documents)


question = st.text_input(
    "Zadaj pytanie o menu KFC:",
    placeholder="Np. Ile kalorii ma Hot Wings?"
)

if question:
    left_col, right_col = st.columns(2)

    with left_col:
        st.subheader("Model bez RAG")

        raw_prompt = f"""
        Odpowiedz na pytanie użytkownika bez korzystania z żadnej dodatkowej bazy wiedzy.

        Pytanie:
        {question}
        """

        raw_answer = ask_llm(raw_prompt)
        st.info(raw_answer)

    with right_col:
        st.subheader("Model z RAG")

        context = get_context(question)

        rag_prompt = f"""
        Jesteś chatbotem odpowiadającym na pytania o menu KFC.

        Odpowiedz WYŁĄCZNIE na podstawie podanego kontekstu.
        Nie zgaduj.
        Jeżeli w kontekście nie ma odpowiedzi, napisz dokładnie:
        "Nie mam tej informacji w bazie wiedzy."

        Kontekst:
        {context}

        Pytanie użytkownika:
        {question}

        Odpowiedź:
        """

        rag_answer = ask_llm(rag_prompt)
        st.success(rag_answer)

    st.divider()

    st.subheader("Kontekst znaleziony w bazie wektorowej")
    with st.expander("Pokaż dokumenty zwrócone przez wyszukiwanie semantyczne"):
        st.text(context)