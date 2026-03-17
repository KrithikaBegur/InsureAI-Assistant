from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
import chromadb

# Step 1 - Load the PDF
print("Loading PDF...")
loader = PyPDFLoader("policy.pdf")
pages = loader.load()
print(f"Loaded {len(pages)} pages!")

# Step 2 - Chunk it
print("Chunking...")
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = splitter.split_documents(pages)
print(f"Created {len(chunks)} chunks!")

# Step 3 - Embed and store using ChromaDB's built-in embeddings
print("Embedding chunks...")
client = chromadb.PersistentClient(path="./vectorstore")
collection = client.get_or_create_collection("insurance_policy")

for i, chunk in enumerate(chunks):
    collection.add(
        documents=[chunk.page_content],
        metadatas=[chunk.metadata],
        ids=[f"chunk_{i}"]
    )
    if i % 20 == 0:
        print(f"Progress: {i}/{len(chunks)} chunks stored...")

print(f"Done! All {len(chunks)} chunks saved to vectorstore!")