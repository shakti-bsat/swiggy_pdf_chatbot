def generate_answer(client, retriever, query):

    results = retriever.invoke(query)

    context = "\n\n".join([doc.page_content for doc in results])

    prompt = f"""
You are an AI assistant answering questions about the Swiggy Annual Report.

Use ONLY the provided context to answer.

If the answer is not present in the document, say:
"Answer not found in the document."

Context:
{context}

Question:
{query}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

