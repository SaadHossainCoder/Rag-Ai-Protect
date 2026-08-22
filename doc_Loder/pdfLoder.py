from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import TokenTextSplitter #this function is good, splitted bas on size

from langchain_text_splitters import RecursiveCharacterTextSplitter #this function is good, splitted bas on size and chunk_size 

data = PyPDFLoader("doc_Loder/GRU.pdf")
doc = data.load()

# split the pdf into chunks
# splitter = TokenTextSplitter(
#     chunk_size = 100,
#     chunk_overlap = 10
# )

# split the pdf into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 10
)
chunks = splitter.split_documents(doc)

print(chunks[0].page_content)
# print(len(chunks))
# print(len(doc))
