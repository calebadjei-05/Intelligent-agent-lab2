import sys
import os

# Add the lab05 folder so we can import rag_agent.py
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag_agent import answer

questions = [
    # Questions that can be answered using one document
    "What time does the clinic open on Saturday?",
    "How can I book an appointment?",
    "What is the format of an NHIS number?",
    "How should I prepare for a lab test?",
    "What services does the clinic provide?",
    "What should I bring for my first visit?",

    # Questions that require information from two documents
    "What are the clinic's Saturday opening hours, and how can I book an appointment?",
    "What services does the clinic offer, and how should I prepare for a lab test?",

    # Questions that cannot be answered from the available documents
    "What is the clinic's email address?",
    "How much does a consultation cost without insurance?",
]

history = []

for i, question in enumerate(questions, 1):
    print(f"=== Question {i} ===")
    print(f"Q: {question}")

    reply, chunks = answer(question, history)

    print(f"A: {reply}")

    # Display the documents used to generate the answer
    sources = sorted(set(chunk["source"] for chunk in chunks))
    print(f"Sources: {', '.join(sources)}")
    print()
