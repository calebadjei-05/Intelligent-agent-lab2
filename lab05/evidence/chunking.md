# Chunking Experiment

## Chunk size 250

| # | Question | Correct? | Notes |
|---|---|---|---|
| 1 | What time does the clinic open on Saturday? | Yes | Found the correct answer in opening_hours.md. |
| 2 | How do I book an appointment? | Yes | Found the correct answer in appointments_and_visits.md. |
| 3 | What is the NHIS number format? | Yes | Refused correctly (not in context). |
| 4 | How should I prepare for a lab test? | Partly | Found the lab preparation document, but the table was split across chunks, so the answer was incomplete. |
| 5 | What services does the clinic offer? | Yes | Found services.md. |
| 6 | What should I bring for my first visit? | Yes | Found the answer in appointments_and_visits.md. |
| 7 | Opening hours on Saturday AND how to book? | Partly | Found the opening hours, but missed the booking part because the two facts were in different small chunks. |
| 8 | Services AND lab preparation? | Partly | Found both, but the answer was fragmented. |
| 9 | What is the clinic's email address? | Yes | Refused correctly. |
| 10 | How much does a consultation cost without insurance? | Yes | Refused correctly. |

**Observations:** Smaller chunks (250) helped with simple single-fact questions, but they hurt multi-part questions. The retrieval often found the right document but the chunk was too small to contain the full answer. The lab test preparation table was split into pieces, so the answer was incomplete. Smaller chunks made retrieval precise but the answers less complete.

## Chunk size 500 (original)

| # | Question | Correct? | Notes |
|---|---|---|---|
| 1 | What time does the clinic open on Saturday? | Yes | Found opening_hours.md. |
| 2 | How do I book an appointment? | Yes | Found appointments_and_visits.md. |
| 3 | What is the NHIS number format? | Yes | Refused correctly. |
| 4 | How should I prepare for a lab test? | Yes | Found the full lab preparation table in lab_test_preparation.md. |
| 5 | What services does the clinic offer? | Yes | Found services.md and appointments_and_visits.md. |
| 6 | What should I bring for my first visit? | Yes | Found the answer. |
| 7 | Opening hours on Saturday AND how to book? | Yes | Found both documents. |
| 8 | Services AND lab preparation? | Yes | Found both documents. |
| 9 | What is the clinic's email address? | Yes | Refused correctly. |
| 10 | How much does a consultation cost without insurance? | Yes | Refused correctly. |

**Observations:** Chunk size 500 gave the best balance. Simple questions worked, multi-part questions worked, and the answers were complete. The chunks were big enough to hold a full fact, but small enough to stay focused on one topic.

## Chunk size 1,000

| # | Question | Correct? | Notes |
|---|---|---|---|
| 1 | What time does the clinic open on Saturday? | Yes | Found opening_hours.md, but the answer included extra information about other days. |
| 2 | How do I book an appointment? | Yes | Found appointments_and_visits.md, but the answer included extra details about other services. |
| 3 | What is the NHIS number format? | Yes | Refused correctly. |
| 4 | How should I prepare for a lab test? | Yes | Found the answer, but the context was noisy and included unrelated test information. |
| 5 | What services does the clinic offer? | Yes | Found services.md, but the answer was long and included details that were not asked for. |
| 6 | What should I bring for my first visit? | Yes | Found the answer, but with extra context. |
| 7 | Opening hours on Saturday AND how to book? | Yes | Found both, but the answer was long and harder to read. |
| 8 | Services AND lab preparation? | Yes | Found both, but the context was noisy. |
| 9 | What is the clinic's email address? | Yes | Refused correctly. |
| 10 | How much does a consultation cost without insurance? | Yes | Refused correctly. |

**Observations:** Larger chunks (1,000) still answered the questions correctly, but the context became noisy. The retriever often pulled in extra information that was not needed, which made the answers longer and less focused. The model sometimes included details that were not asked for. Larger chunks are better for questions that need a lot of context, but worse for simple, direct questions.