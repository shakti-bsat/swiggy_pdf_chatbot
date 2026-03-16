def create_retriever(vector_db):

    retriever = vector_db.as_retriever(
        search_kwargs={"k": 3}
    )

    print("Retriever ready.")
    return retriever