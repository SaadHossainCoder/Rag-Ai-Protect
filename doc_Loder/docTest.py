from langchain_community.document_loaders import TextLoader

data = TextLoader("doc_Loder/notes.txt")
# print(data)

doc = data.load()
print(doc[0].page_content)
