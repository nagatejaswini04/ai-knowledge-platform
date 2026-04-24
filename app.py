import streamlit as st
from rag_module import RAG
from data_module import DataAnalyzer
from sql_module import SQLModule
import PyPDF2

rag = RAG()
data = DataAnalyzer()
sql = SQLModule()

st.title("AI Knowledge Platform")

# Upload CSV
csv_file = st.file_uploader("Upload CSV", type=["csv"])
if csv_file:
    data.load_csv(csv_file)
    sql.load_dataframe(data.df)
    st.write("Data Summary")
    st.write(data.summary())

# Upload PDF
pdf_file = st.file_uploader("Upload PDF", type=["pdf"])
if pdf_file:
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    rag.ingest(text)
    st.success("Document processed")

query = st.text_input("Ask something")

if query:
    if "select" in query.lower():
        result = sql.query(query)
        st.write("SQL Result:", result)

    elif data.df is not None:
        st.write("Correlation Matrix")
        st.write(data.correlation())

    elif rag.db is not None:
        answer, sources = rag.query(query)
        st.write("Answer:", answer)

        st.write("Sources:")
        for doc in sources:
            st.write(doc.page_content[:200])