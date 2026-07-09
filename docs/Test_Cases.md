# Sample Test Cases

The following test cases were used to verify the functionality of the AI FAQ Assistant.

| Test Case | User Input | Expected Result | Status |
|------------|------------|-----------------|--------|
| TC-01 | Upload a valid PDF | PDF is processed successfully and indexed | ✅ Pass |
| TC-02 | Upload without selecting a PDF | Display "Please choose a PDF." | ✅ Pass |
| TC-03 | Ask a question before uploading a PDF | Display "Please upload a PDF first." | ✅ Pass |
| TC-04 | What is her CGPA? | Returns the CGPA from the uploaded PDF | ✅ Pass |
| TC-05 | List all projects | Returns all projects listed in the PDF | ✅ Pass |
| TC-06 | What programming languages does she know? | Returns Java, JavaScript, Python, C++, C, SQL | ✅ Pass |
| TC-07 | Which project uses AI? | Returns AI-related projects from the PDF | ✅ Pass |
| TC-08 | Ask a question not present in the PDF | Returns "I couldn't find that information in the uploaded PDF." | ✅ Pass |
| TC-09 | Ask a follow-up question | Uses conversation history to answer correctly | ✅ Pass |
| TC-10 | Upload a different PDF | Clears previous conversation and indexes the new PDF | ✅ Pass |

---

## Test Summary

- Total Test Cases: **10**
- Passed: **10**
- Failed: **0**

The application successfully handled valid inputs, invalid inputs, follow-up questions, and document-specific queries.