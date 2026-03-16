import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv()

from llm import initialize_llm
from rag_query import generate_answer
from retriever import create_retriever
from load import load_documents
from embeddings import create_embeddings
from vec_db import create_vector_db
from chunk import split_documents

def main():

    print("\n=== Swiggy Annual Report RAG Assistant ===\n")

    client = initialize_llm()

    documents = load_documents("data/swiggy_annual_report.pdf")

    chunks = split_documents(documents)

    embeddings = create_embeddings()

    vector_db = create_vector_db(chunks, embeddings)

    retriever = create_retriever(vector_db)

    while True:

        query = input("\nAsk a question (type 'exit' to quit): ")

        if query.lower() == "exit":
            print("Exiting application.")
            break

        answer = generate_answer(client, retriever, query)

        print("\nAnswer:\n")
        print(answer)




if __name__ == "__main__":
    main()