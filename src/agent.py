from vector_store import create_vector_store
from tools import ask_llm

vectorstore = create_vector_store()

retriever = vectorstore.as_retriever()

print("AI Agent Ready. Ask questions.\n")

while True:

    question = input("You: ")

    docs = retriever.get_relevant_documents(question)

    context = "\n".join([d.page_content for d in docs])

    prompt = f"""
Use the context below to answer the question.

Context:
{context}

Question:
{question}
"""

    answer = ask_llm(prompt)

    print("\nAgent:", answer, "\n")