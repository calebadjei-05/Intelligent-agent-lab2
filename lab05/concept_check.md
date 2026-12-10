# Lab 5: Beliefs and Memory: Retrieval (RAG): Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Name the three sources of an LLM agent's beliefs and say which one can be wrong without anyone noticing.

**Answer:** The three sources are the system prompt, the retrieved documents (context), and the conversation history (short-term memory). The conversation history is the one that can be wrong without anyone noticing, because if the user says something incorrect early on, the agent may treat it as true for the rest of the conversation. No one checks the history the way they check a document.

## Q2. Why do we use overlap when splitting text into chunks?

**Answer:** Overlap makes sure that no important information is lost at the boundary between two chunks. If a sentence is split across two chunks, the overlap means the full sentence still appears in at least one chunk. Without overlap, a fact that starts at the end of one chunk and ends at the start of the next would be cut in half and might never be retrieved.

## Q3. The agent answers "The lab opens at 7am on Saturday" but no document says so. What is this failure called, and name two ways to reduce it.

**Answer:** This failure is called hallucination (or an ungrounded answer). Two ways to reduce it are: (1) use a strict prompt that says "answer only from the context, and if the answer is not there, say I don't have that information"; and (2) add a relevance threshold so that if the retrieved chunks are not close enough to the question, the agent refuses instead of calling the model.

## Q4. Why must "What about Sunday?" be rewritten before retrieval?

**Answer:** "What about Sunday?" has no meaning on its own. It only makes sense if you know the previous question was about Saturday opening hours. If you send it to the retriever as it is, the retriever will not know what "Sunday" refers to and will return irrelevant chunks. Rewriting it as a standalone question (for example, "What are the opening hours on Sunday?") gives the retriever the full meaning so it can find the right documents.