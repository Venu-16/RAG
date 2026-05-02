from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader
loader = TextLoader(file_path='sample.txt')
document = loader.load()
splitter = RecursiveCharacterTextSplitter(
            chunk_size=100,
            chunk_overlap=0,
            separators=['\n\n', '\n', ' ', '']
)

chunks = splitter.split_documents(document)
print(len(chunks))
print(chunks[0].page_content[:100])
print(chunks[0].metadata)