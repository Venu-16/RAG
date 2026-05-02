from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader

loader = TextLoader(file_path='sample.txt')
document = loader.load()
splitter = CharacterTextSplitter(
            chunk_size=100,
            chunk_overlap=0,
            separator=''
            )

chunks = splitter.split_documents(document)

print(len(chunks))
print(chunks[0].page_content[:100])
print(chunks[0].metadata)