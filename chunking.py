'''
doc loader : 
creates document objects

'''
from langchain_community.document_loaders import PyPDFLoader  # pip install pypdf
from langchain_text_splitters import RecursiveCharacterTextSplitter

PATH = "D:/GenAi-Ai-Agentic Ai-Training/Nov-26/gpt-1paper.pdf"

# create the loader object
loader = PyPDFLoader(PATH)
print("Loader object created ")

# create the document object : page content and metadata
document_object = loader.load()
print("Document object created ")
print(f"Textual dump : \n{document_object}")
print("How many document objects : ", len(document_object))
# 12 will be created - in pdfs : 1 page = 1 document object
print("="*100)
print("Page content of Document object 1 : ", document_object[0].page_content)
print("Metadata of Document object 1 : ", document_object[0].metadata)
print("="*100)

# text splitting process : split the document into smaller chunks

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 300,
    chunk_overlap = 120,
)

# chunks 
# chunk the document objects we created
chunks= text_splitter.split_documents(document_object)
print(f"Chunks created : {len(chunks)}")
# print content of the first chunk and the second chunk
print("="*100)
print("Content of chunk 1 : ", chunks[0].page_content)
print("="*100)
print("Content of chunk 2 : ", chunks[1].page_content)