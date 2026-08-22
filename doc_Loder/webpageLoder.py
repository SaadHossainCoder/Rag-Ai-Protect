from langchain_community.document_loaders import WebBaseLoader

url = "https://www.apple.com/in/macbook-pro/"

data = WebBaseLoader(url)

doc = data.load()

# print(len(doc))
print(doc[0].page_content)