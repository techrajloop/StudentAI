from pathlib import Path

from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from backend.config import api_key


# ==========================================
# Project Paths
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data"

CHROMA_DIR = BASE_DIR / "chroma_db"


# ==========================================
# Load Documents
# ==========================================

def load_documents():
    """
    data folder se saari TXT files load karta hai.
    """

    documents = []

    for file_path in DATA_DIR.glob("*.txt"):

        text = file_path.read_text(
            encoding="utf-8"
        )

        documents.append({
            "text": text,
            "source": file_path.name
        })

    print("Documents loaded:", len(documents))

    return documents


# ==========================================
# Create / Load Vector Store
# ==========================================

def create_vector_store():
    """
    Chroma vector database create karta hai.
    Agar database already populated hai,
    to dobara documents add nahi karta.
    """

    documents = load_documents()

    if not documents:

        raise ValueError(
            "Data folder me koi .txt file nahi mili."
        )


    # ==========================================
    # Text Splitter
    # ==========================================

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )


    texts = []
    metadatas = []


    # ==========================================
    # Create Chunks
    # ==========================================

    for document in documents:

        chunks = splitter.split_text(
            document["text"]
        )

        for chunk in chunks:

            texts.append(chunk)

            metadatas.append({
                "source": document["source"]
            })


    print("Total chunks:", len(texts))


    # ==========================================
    # Embeddings
    # ==========================================

    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001",
        google_api_key=api_key
    )


    # ==========================================
    # Chroma Vector Store
    # ==========================================

    vector_store = Chroma(
        collection_name="studentai_documents",

        embedding_function=embeddings,

        persist_directory=str(
            CHROMA_DIR
        )
    )


    # ==========================================
    # Check Existing Documents
    # ==========================================

    existing_count = vector_store._collection.count()

    print(
        "Existing Chroma documents:",
        existing_count
    )


    # ==========================================
    # Add Documents Only If Empty
    # ==========================================

    if existing_count == 0:

        print(
            "Chroma database empty. Adding documents..."
        )


        ids = [
            f"doc-{i}"
            for i in range(len(texts))
        ]


        vector_store.add_texts(

            texts=texts,

            metadatas=metadatas,

            ids=ids
        )


        print(
            "Documents successfully added to Chroma."
        )

    else:

        print(
            "Chroma database already contains documents."
        )


    return vector_store


# ==========================================
# Get Retriever
# ==========================================

def get_retriever():
    """
    Chroma vector database se retriever return karta hai.
    """

    print("Getting retriever...")

    vector_store = create_vector_store()


    retriever = vector_store.as_retriever(

        search_kwargs={
            "k": 3
        }

    )


    print("Retriever ready.")

    return retriever