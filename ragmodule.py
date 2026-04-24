from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS
from transformers import pipeline

class RAG:
    def __init__(self):
        self.embedder = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        self.generator = pipeline("text2text-generation", model="google/flan-t5-base")
        self.db = None

    def ingest(self, text):
        splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = splitter.split_text(text)
        self.db = FAISS.from_texts(chunks, self.embedder)

    def query(self, question):
        docs = self.db.similarity_search(question, k=3)
        context = "\n".join([doc.page_content for doc in docs])

        prompt = f"""
Answer based only on the context:

{context}

Question: {question}
Answer:
"""
        result = self.generator(prompt, max_length=200)[0]['generated_text']
        return result, docs