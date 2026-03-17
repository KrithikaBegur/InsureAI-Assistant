import chromadb

# Step 1 - Connect to our saved vectorstore
print("Loading vectorstore...")
client = chromadb.PersistentClient(path="./vectorstore")
collection = client.get_collection("insurance_policy")
print(f"Loaded! Collection has {collection.count()} chunks")

# Step 2 - Ask a question!
question = "Is dental treatment covered?"

# Step 3 - Search for relevant chunks
print(f"\nSearching for: '{question}'")
results = collection.query(
    query_texts=[question],
    n_results=3
)

# Step 4 - Show what was found
print("\nTop 3 relevant chunks found:")
print("=" * 50)
for i, doc in enumerate(results['documents'][0]):
    print(f"\nChunk {i+1}:")
    print(doc)
    print("-" * 50)