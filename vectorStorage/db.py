from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings

docs = [
    Document(page_content="Python is widely used in Artificial Intelligence.", metadata={"source": "AI_book"}),
    Document(page_content="Pandas is used for data analysis in Python.", metadata={"source": "DataScience_book"}),
    Document(page_content="Neural networks are used in deep learning.", metadata={"source": "DL_book"}),
]

embedding = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"

)

vector = Chroma.from_documents(
    documents=docs, 
    embedding=embedding,
    persist_directory="chroma-db"
)

result = vector.similarity_search("what is used for data analysis" ,k=1)

for r in result:
    print(r.page_content)
    print(r.metadata)
    