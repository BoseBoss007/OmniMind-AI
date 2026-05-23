import ollama

from app.rag.retriever import retrieve_chunks


# -----------------------------------
# Ask Question
# -----------------------------------
def ask_question(query: str):

    # Retrieve chunks
    chunks = retrieve_chunks(
        query=query,
        top_k=15
    )

    # No chunks
    if len(chunks) == 0:

        return {
            "answer": "No relevant content found in the uploaded PDF.",
            "sources": []
        }

    # Build context
    context = "\n\n".join(
        chunks[:12]
    )

    # Prompt
    prompt = f"""
You are an expert AI Research Assistant.

Your task is to answer questions ONLY using the uploaded research paper context.

Instructions:
- Answer accurately and concisely.
- If the paper contains the answer, provide it clearly.
- Do NOT say "I could not find the answer" unless absolutely necessary.
- Use the research context intelligently.
- The answer may appear in the abstract, introduction, conclusion, or methodology.

========================
RESEARCH PAPER CONTEXT
========================

{context}

========================
QUESTION
========================

{query}

========================
ANSWER
========================
"""

    # Generate answer
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response["message"]["content"]

    return {
        "answer": answer,
        "sources": chunks
    }