from langchain_community.document_loaders import PyPDFLoader, TextLoader, DirectoryLoader

loader = DirectoryLoader('Books' , glob='**/*.txt', loader_cls=TextLoader)

doc = loader.load()

print(len(doc))

print(doc[0].page_content[:100])
print(doc[0].metadata)