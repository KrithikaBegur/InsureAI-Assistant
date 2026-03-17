import chromadb
import os
from langchain_google_genai import ChatGoogleGenerativeAI

# Your FREE Gemini API key
os.environ["GOOGLE_API_KEY"] = "AIzaSyCjfI_BI0xcFjKOKeg1nAXrlOhWBJBAaOo"

# Step 1 - Connect to vectorstore
print("Loading insurance policy database...")
client = chromadb.PersistentClient(path="./vectorstore")
collection = client.get_collection("insurance_policy")
print(f"Ready! {collection.count()} chunks loaded!")

# Step 2 - Setup Gemini (FREE!)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=os.environ["GOOGLE_API_KEY"]
)

# Step 3 - The RAG function
def ask_insurance_bot(question):
    print(f"\nYou asked: {question}")
    print("Searching policy...")
    
    # Retrieve relevant chunks
    results = collection.query(
        query_texts=[question],
        n_results=3
    )
    
    # Combine chunks into context
    context = "\n\n".join(results['documents'][0])
    
    # Build the prompt
    prompt = f"""You are a helpful insurance assistant. 
A customer has a question about their Health Companion insurance policy.

Use ONLY the following policy excerpts to answer the question.
If the answer is not in the excerpts, say "I couldn't find that in the policy."

POLICY EXCERPTS:
{context}

CUSTOMER QUESTION:
{question}

Give a clear, helpful answer in simple language."""

    # Ask Gemini
    response = llm.invoke(prompt)
    return response.content

# Step 4 - Chat loop!
print("\n" + "="*50)
print("🏥 Insurance Policy Assistant is Ready!")
print("Type 'quit' to exit")
print("="*50)

while True:
    question = input("\nAsk a question: ")
    if question.lower() == 'quit':
        print("Goodbye!")
        break
    answer = ask_insurance_bot(question)
    print(f"\n🤖 Assistant: {answer}")