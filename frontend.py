
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Intelligent Document Assistant",
    page_icon="📚",
    layout="wide"
)

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = None


def get_documents():
    try:
        response = requests.get(f"{API_URL}/documents")
        response.raise_for_status()
        data = response.json()
        return data.get("documents", [])
    except requests.RequestException:
        st.error("Could not connect to the backend.")
        return []


def start_new_chat():
    conversation_id = st.session_state.conversation_id

    if conversation_id:
        try:
            requests.delete(
                f"{API_URL}/conversations/{conversation_id}"
            )
        except requests.RequestException:
            pass

    st.session_state.messages = []
    st.session_state.conversation_id = None


# Sidebar
st.sidebar.title("📚 Document Manager")

if st.sidebar.button("➕ New Chat", use_container_width=True):
    start_new_chat()
    st.rerun()

uploaded_files = st.sidebar.file_uploader(
    "Upload PDF documents",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    if st.sidebar.button("Upload Documents"):
        for uploaded_file in uploaded_files:
            try:
                response = requests.post(
                    f"{API_URL}/upload",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf"
                        )
                    }
                )
                response.raise_for_status()
                st.sidebar.success(
                    f"Uploaded: {uploaded_file.name}"
                )
            except requests.RequestException as error:
                st.sidebar.error(
                    f"Upload failed: {uploaded_file.name}"
                )

        start_new_chat()
        st.rerun()


# Display uploaded documents
st.sidebar.subheader("Your Documents")

documents = get_documents()

for document in documents:
    col1, col2 = st.sidebar.columns([4, 1])

    col1.write(document["filename"])

    if col2.button("🗑️", key=document["id"]):
        try:
            response = requests.delete(
                f"{API_URL}/documents/{document['id']}"
            )
            response.raise_for_status()
            start_new_chat()
            st.rerun()
        except requests.RequestException:
            st.sidebar.error("Could not delete document.")


# Main chat interface
st.title("📚 Intelligent Document Assistant")
st.caption("Ask questions about your uploaded PDF documents.")

# Display conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
question = st.chat_input(
    "Ask something about your documents...",
    disabled=len(documents) == 0
)

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = requests.post(
                    f"{API_URL}/ask",
                    json={
                        "question": question,
                        "conversation_id": st.session_state.conversation_id
                    }
                )

                # Backend may have restarted and lost its conversations.
                if response.status_code == 404 and st.session_state.conversation_id:
                    st.session_state.conversation_id = None

                    response = requests.post(
                        f"{API_URL}/ask",
                        json={
                            "question": question,
                            "conversation_id": None
                        }
                    )

                response.raise_for_status()
                result = response.json()

                st.session_state.conversation_id = result["conversation_id"]
                answer = result["answer"]

                st.markdown(answer)

                # Display source information
                sources = result.get("sources", [])

                if sources:
                    with st.expander("📖 View Sources"):
                        for source in sources:
                            st.write(
                                f"Page {source['page']}: "
                                f"{source.get('filename', 'Uploaded document')}"
                            )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.RequestException as error:
                st.error(f"Request failed: {error}")
