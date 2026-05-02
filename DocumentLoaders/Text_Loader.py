from langchain_community.document_loaders import TextLoader

loader = TextLoader("Example.txt")

documents = loader.load()

print(documents)
# Output:
# [Document(page_content='This is an example text file.\nIt contains multiple lines of text.\nThis is the third line.', metadata={})]
