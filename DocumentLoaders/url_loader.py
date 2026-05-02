from langchain_community.document_loaders import WebBaseLoader

url = "https://en.wikipedia.org/wiki/Artificial_intelligence"



loader = WebBaseLoader(url , encoding='utf-8')
# we can also give the list of urls to load multiple documents at once

document = loader.load()

print(document[0].page_content[:1000])
print(document[0].metadata)
