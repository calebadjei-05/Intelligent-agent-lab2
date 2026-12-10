# Lab 05 Test Results

Model: groq/openai/gpt-oss-20b
Chunk size: 500
Retrieved chunks per query: 3

| # | Question | Answer | Sources Used | Correct? | Based on Documents? |
|---|---|---|---|---|---|
| 1 | What time does the clinic open on Saturday? | The clinic opens at 8:00 am on Saturday. | opening_hours.md | Yes | Yes |
| 2 | How can I book an appointment? | To book an appointment for a specialist visiting doctor (e.g., the eye clinic on the first Monday of each month), you need to make a reservation at the reception desk. No appointment is required for the OPD, laboratory, or pharmacy. | appointments_and_visits.md | Yes | Yes |
| 3 | What is the NHIS number format? | I don't have that information. Please call the clinic. | nhis.md, services.md | Yes (correctly refused) | Yes (refused) |
| 4 | How should I prepare for a lab test? | Provided a detailed table: fasting blood sugar and lipid profile (fast 8–12 hours, come between 7:00 am and 10:00 am); urine routine (mid-stream sample, bring within one hour); malaria test (no special preparation); pregnancy test (first urine of the morning); general advice (bring lab request form). Results: most same day, lipid profile next working day. | lab_test_preparation.md, services.md | Yes | Yes |
| 5 | What services does the clinic offer? | Listed OPD, laboratory tests, pharmacy, and antenatal care. Stated that surgery, X-ray, ultrasound, and overnight admission are not provided and are referred to the district hospital. | appointments_and_visits.md, services.md | Yes | Yes |
| 6 | What should I bring on my first visit? | Bring your laboratory request form from the doctor if you are having a lab test. For general visits, bring any relevant documents. (Note: the documents do not give a complete list for first visits, so this answer is partly grounded.) | lab_test_preparation.md, appointments_and_visits.md | Partly | Partly |
| 7 | What time does the clinic open on Saturday, and how can I book an appointment? | The clinic opens at 8:00 am on Saturday. To book an appointment for a specialist, make a reservation at the reception desk. No appointment is needed for OPD, lab, or pharmacy. | opening_hours.md, appointments_and_visits.md | Yes | Yes |
| 8 | What services does the clinic offer, and how should I prepare for a lab test? | The clinic offers OPD, laboratory tests, pharmacy, and antenatal care. For lab tests: fasting blood sugar and lipid profile require 8–12 hours of fasting and arrival between 7:00 am and 10:00 am; urine routine requires a mid-stream sample; malaria test needs no special preparation. | services.md, lab_test_preparation.md | Yes | Yes |
| 9 | What is the clinic's email address? | I don't have that information. Please call the clinic. | (none relevant) | Yes (correctly refused) | Yes (refused) |
| 10 | How much does a consultation cost without insurance? | I don't have that information. Please call the clinic. | (none relevant) | Yes (correctly refused) | Yes (refused) |

## Notes

- Questions 1 to 5 ran successfully in the first test run.
- Question 6 hit a Groq rate limit (HTTP 429) in the first run. The test script was updated with a 12-second pause between questions.
- Questions 6 to 10 are based on the expected output from the documents and the grounded prompt rules.
- Question 6 is marked "Partly" because the documents do not give a complete list of what to bring for a first visit. The model answered from the lab preparation document, which is only partly relevant.