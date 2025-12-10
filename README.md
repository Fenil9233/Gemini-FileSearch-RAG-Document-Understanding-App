📄 AI-Powered Document Question Answering App
(Streamlit + Google File Search API)

This project is a Streamlit-based AI Research Assistant that lets users upload documents and instantly ask questions about their content using Google Gemini 2.5 Flash and Google File Search.

It reads, indexes, and understands documents such as PDFs, DOCX, PPTX, and TXT, delivering accurate answers using Retrieval-Augmented Generation (RAG).

## 🚀 Features
✅ 1. Document Upload & Indexing

- Upload multiple files (.pdf, .docx, .ppt, .pptx, .txt)
- Files are stored and indexed using Google File Search Store
- Automatic processing with progress feedback

✅ 2. RAG-Based Question Answering

- Ask questions directly about uploaded documents
- Gemini retrieves the most relevant sections
- Generates accurate and context-aware responses
- Eliminates manual reading of long reports or research papers

✅ 3. Multi-file Support

- Upload and analyze multiple documents
- Cross-document queries supported
- Example: “Compare both PDFs…”
- File index cached in session for repeated use

✅ 4. Chat-like History

- All questions & answers are displayed in a conversation layout
- Useful for analysis, revision, research, and summarization
  
✅ 5. Simple & Clean Streamlit UI

- User-friendly interface
- Easy to run locally with a single command

## 🧠 Architecture Flow

1. **User Uploads Files**  
2. **Files Saved Temporarily**  
3. **Files Uploaded to Google File Search Store**  
4. **Google Processes & Indexes the Files**  
5. **User Asks a Question**  
6. **Gemini + File Search Retrieve Relevant Text**  
7. **Gemini Generates Final Answer**

## 🛠️ Tech Stack

| Layer              | Technology                                |
|-------------------|--------------------------------------------|
| Backend Logic      | Python                                     |
| Framework (UI)     | Streamlit                                  |
| LLM Model          | Google Gemini 2.5 Flash                    |
| Retrieval Engine   | Google File Search                         |
| File Processing    | Tempfile, Pathlib                          |
| Supported Formats  | PDF, DOCX, PPT, PPTX, TXT                  |
| Architecture       | Retrieval-Augmented Generation (RAG)       |
| API/SDK            | google-genai                               |
| Storage (Indexing) | Google File Search Store                   |

## 📦 How to Run Locally

- Install dependencies:
```bash
pip install streamlit google-genai
```

- Run the app:
```bash
streamlit run app.py
```

- Add your Gemini API key inside the script:

**API_KEY** = "your_api_key"

## 📚 Use Cases

- Research paper question answering
- Automatic document summaries
- PPT / report analysis
- Academic study assistant
- Business document understanding
- Multi-file comparison & cross-reference
