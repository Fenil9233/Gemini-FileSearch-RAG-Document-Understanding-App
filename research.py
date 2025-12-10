import os
import time
import tempfile
from pathlib import Path

import streamlit as st
from google import genai
from google.genai import types, errors



# 1. Create Gemini client (uses your existing API key)

API_KEY = "AIzaSyCLbuo_JDO4nAkF8AUbrkTgDQkLSIrxlr4"
client = genai.Client(api_key=API_KEY)



# 2. Helpers to manage File Search Store

def get_or_create_file_search_store() -> str:
    """Create a File Search Store once and cache its name in session state."""
    if "file_search_store_name" in st.session_state:
        return st.session_state["file_search_store_name"]

    store = client.file_search_stores.create(
        config={"display_name": "streamlit-file-search-store"}
    )
    st.session_state["file_search_store_name"] = store.name
    return store.name


def upload_file_to_store(uploaded_file, store_name: str):
    """Save uploaded file to a temp path and upload it to File Search."""
    # Save to a temporary directory
    suffix = Path(uploaded_file.name).suffix
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded_file.getbuffer())
        tmp_path = tmp.name

    operation = client.file_search_stores.upload_to_file_search_store(
        file=tmp_path,
        file_search_store_name=store_name,
        config={"display_name": uploaded_file.name},
    )

    with st.spinner(f"Uploading {uploaded_file.name} and waiting for processing..."):
        while not getattr(operation, "done", False):
            time.sleep(3)
            operation = client.operations.get(operation)
    st.success(f"File '{uploaded_file.name}' uploaded and indexed successfully.")

    # Optionally remove temp file
    try:
        os.remove(tmp_path)
    except OSError:
        pass


def ask_with_file_search(question: str, store_name: str) -> str:
    """Call Gemini with File Search tool and return the answer text."""
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=question,
            config=types.GenerateContentConfig(
                tools=[
                    types.Tool(
                        file_search=types.FileSearch(
                            file_search_store_names=[store_name]
                        )
                    )
                ]
            ),
        )
        return response.text
    except errors.ClientError as e:
        return f"Gemini API error: {e}"



# 3. Streamlit UI

def main():
    st.set_page_config(page_title="Research QA with Gemini", page_icon="📄", layout="wide")
    st.title("📄 Research Question Answering with Google File Search")

    st.markdown(
        "Upload one or more documents (`.txt`, `.pdf`, `.ppt`, `.pptx`, `.docx`) "
        "and then ask questions about them. The app will keep answering until you close it."
    )

    store_name = get_or_create_file_search_store()
    st.info(f"Using File Search Store: `{store_name}`")

    # File upload section
    uploaded_files = st.file_uploader(
        "Upload documents",
        type=["txt", "pdf", "ppt", "pptx", "docx"],
        accept_multiple_files=True,
    )

    if uploaded_files:
        if st.button("Upload & Index Files"):
            for uf in uploaded_files:
                upload_file_to_store(uf, store_name)

    st.markdown("---")

    # Q&A section
    st.subheader("Ask a question about your uploaded files")
    question = st.text_input("Your question")

    if "history" not in st.session_state:
        st.session_state["history"] = []

    if st.button("Ask") and question.strip():
        answer = ask_with_file_search(question.strip(), store_name)
        st.session_state["history"].append((question.strip(), answer))

    # Display history (so you can ask many questions without 'quit')
    if st.session_state["history"]:
        st.markdown("### Conversation")
        for i, (q, a) in enumerate(st.session_state["history"], start=1):
            st.markdown(f"**Q{i}:** {q}")
            st.markdown(f"**A{i}:** {a}")
            st.markdown("---")


if __name__ == "__main__":
    main()