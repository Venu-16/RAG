from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path='Example.csv')

document = loader.load()

print(len(document))
print(document[0].page_content[:100])
print(document[0].metadata)
