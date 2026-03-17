from langchain_community.document_loaders import PyPDFLoader

# Load the insurance policy PDF
loader = PyPDFLoader("policy.pdf")
pages = loader.load()

# Let's see what we got!
print(f"Total pages loaded: {len(pages)}")
print("----")
print("First 500 characters of the policy:")
print(pages[0].page_content[:500])