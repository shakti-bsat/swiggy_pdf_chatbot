from langchain_community.vectorstores import Chroma

def create_vector_db(chunks, embeddings):

    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="vector_db"
    )
    vector_db.persist()

    print("Vector database created.")
    return vector_db

