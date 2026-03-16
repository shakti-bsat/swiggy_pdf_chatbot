from langchain_community.document_loaders import PyPDFLoader

def load_documents(pdf_path):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    print(f"Loaded {len(documents)} pages from PDF.")
    return documents