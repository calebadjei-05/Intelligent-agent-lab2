
import os
import chromadb
from litellm import completion


MODEL = os.environ.get("LLM_MODEL", "groq/openai/gpt-oss-20b")


# Connect to the Chroma database
client = chromadb.PersistentClient(path="db")
collection = client.get_or_create_collection("clinic")


# Find the most relevant document chunks
def retrieve(question: str, k: int = 3):
    results = collection.query(
        query_texts=[question],
        n_results=k
    )

    chunks = []

    for i in range(len(results["documents"][0])):
        chunks.append({
            "text": results["documents"][0][i],
            "source": results["metadatas"][0][i]["source"],
            "distance": results["distances"][0][i]
        })

    return chunks


# Use the conversation history to understand follow-up questions
def rewrite_question(question: str, history: list) -> str:
    if not history:
        return question

    previous_messages = "\n".join(
        f"User: {item['user']}\nAssistant: {item['assistant']}"
        for item in history
    )

    prompt = f"""Here is the previous conversation:

{previous_messages}

The user is now asking: "{question}"

Rewrite this as a complete question that can be understood on its own.
Return only the rewritten question.
"""

    response = completion(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content.strip()


# Generate an answer using the retrieved information
def answer(question: str, history: list, k: int = 3):
    # Make the question clearer if it depends on previous messages
    standalone_question = rewrite_question(question, history)

    # Search for relevant information
    chunks = retrieve(standalone_question, k=k)

    # Collect the retrieved text and its source
    context = ""
    for chunk in chunks:
        context += f"[{chunk['source']}]\n{chunk['text']}\n\n"

    # Include the previous conversation
    previous_messages = ""
    for item in history:
        previous_messages += (
            f"User: {item['user']}\n"
            f"Assistant: {item['assistant']}\n"
        )

    prompt = f"""You are a clinic help desk assistant.

Follow these rules:
1. Use only the information provided in the context.
2. Cite the source file after each relevant fact, using square brackets. For example: [nhis.md].
3. If the answer cannot be found in the context, reply exactly:
"I don't have that information. Please call the clinic."

Context:
{context}

Previous conversation:
{previous_messages}

Question: {question}
"""

    response = completion(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    reply = response.choices[0].message.content.strip()

    # Keep the conversation for follow-up questions
    history.append({
        "user": question,
        "assistant": reply
    })

    return reply, chunks


# Try out the assistant
if __name__ == "__main__":
    history = []

    question1 = "What time does the lab open on Saturday?"
    print(f"Q: {question1}")

    reply1, chunks1 = answer(question1, history)
    print(f"A: {reply1}\n")

    question2 = "What about Sunday?"
    print(f"Q: {question2}")

    reply2, chunks2 = answer(question2, history)
    print(f"A: {reply2}\n")
