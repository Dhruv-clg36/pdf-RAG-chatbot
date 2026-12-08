<<<<<<< HEAD
import os
import streamlit as st
import requests


# Backend URL

try:
    API_URL = st.secrets["API_URL"]
except Exception:
    API_URL = os.getenv(
        "API_URL",
        "http://127.0.0.1:8000"
    )


# Page configuration
st.set_page_config(
    page_title="PDF RAG Assistant",
    page_icon="📚",
    layout="wide"
)


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar
with st.sidebar:

    st.title("📚 PDF RAG Assistant")

    st.markdown("---")

    st.subheader("Upload PDF")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if st.button(
        "Upload and Process",
        disabled=uploaded_file is None,
        use_container_width=True
    ):

        try:

            with st.spinner("Processing PDF..."):

                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf"
                    )
                }

                response = requests.post(
                    f"{API_URL}/api/upload",
                    files=files,
                    timeout=600
                )

                response.raise_for_status()

                result = response.json()

                st.success(result["message"])

                st.write("**File:**", result["filename"])
                st.write("**Pages:**", result["pages"])
                st.write("**Chunks:**", result["chunks"])

        except requests.RequestException as e:

            st.error(f"Upload failed: {e}")

    st.markdown("---")

    st.subheader("Settings")

    top_k = st.slider(
        "Number of retrieved chunks",
        min_value=1,
        max_value=10,
        value=3
    )

    min_score = st.slider(
        "Minimum similarity score",
        min_value=0.0,
        max_value=1.0,
        value=0.1,
        step=0.05
    )

    st.markdown("---")

    if st.button(
        "Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []
        st.rerun()


# Main page
st.title("💬 Chat with your PDF")

st.caption(
    "Upload your PDF document and ask questions "
    "based on its content."
)

st.markdown("---")


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):

            with st.expander("View Sources"):

                for source in message["sources"]:

                    st.write(
                        f"**Source:** {source['source']}"
                    )

                    page = source["page"]

                    if isinstance(page, int):
                        page = page + 1

                    st.write(f"**Page:** {page}")

                    st.write(
                        f"**Similarity:** {source['score']:.4f}"
                    )

                    st.caption(source["preview"])

                    st.markdown("---")


# Chat input
query = st.chat_input(
    "Ask something about your PDF..."
)


if query:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    with st.chat_message("user"):
        st.markdown(query)

    # Get answer from FastAPI
    with st.chat_message("assistant"):

        try:

            with st.spinner("Searching your documents..."):

                payload = {
                    "query": query,
                    "top_k": top_k,
                    "min_score": min_score
                }

                response = requests.post(
                    f"{API_URL}/api/query",
                    json=payload,
                    timeout=120
                )

                response.raise_for_status()

                result = response.json()

            answer = result["answer"]
            sources = result.get("sources", [])

            st.markdown(answer)

            st.caption(
                f"Confidence score: {result.get('confidence', 0):.4f}"
            )

            if sources:

                with st.expander("View Sources"):

                    for source in sources:

                        st.write(
                            f"**Source:** {source['source']}"
                        )

                        page = source["page"]

                        if isinstance(page, int):
                            page = page + 1

                        st.write(f"**Page:** {page}")

                        st.write(
                            f"**Similarity:** {source['score']:.4f}"
                        )

                        st.caption(source["preview"])

                        st.markdown("---")

            # Save assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": sources
            })

        except requests.RequestException as e:

            error_message = f"Could not connect to RAG API: {e}"

            st.error(error_message)

            st.session_state.messages.append({
                "role": "assistant",
                "content": error_message,
                "sources": []
            })

        except Exception as e:

            error_message = f"Something went wrong: {e}"

            st.error(error_message)

            st.session_state.messages.append({
                "role": "assistant",
                "content": error_message,
                "sources": []
            })
=======
import os
import streamlit as st
import requests


# Backend URL

try:
    API_URL = st.secrets["API_URL"]
except Exception:
    API_URL = os.getenv(
        "API_URL",
        "http://127.0.0.1:8000"
    )


# Page configuration
st.set_page_config(
    page_title="PDF RAG Assistant",
    page_icon="📚",
    layout="wide"
)


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar
with st.sidebar:

    st.title("📚 PDF RAG Assistant")

    st.markdown("---")

    st.subheader("Upload PDF")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if st.button(
        "Upload and Process",
        disabled=uploaded_file is None,
        use_container_width=True
    ):

        try:

            with st.spinner("Processing PDF..."):

                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf"
                    )
                }

                response = requests.post(
                    f"{API_URL}/api/upload",
                    files=files,
                    timeout=600
                )

                response.raise_for_status()

                result = response.json()

                st.success(result["message"])

                st.write("**File:**", result["filename"])
                st.write("**Pages:**", result["pages"])
                st.write("**Chunks:**", result["chunks"])

        except requests.RequestException as e:

            st.error(f"Upload failed: {e}")

    st.markdown("---")

    st.subheader("Settings")

    top_k = st.slider(
        "Number of retrieved chunks",
        min_value=1,
        max_value=10,
        value=3
    )

    min_score = st.slider(
        "Minimum similarity score",
        min_value=0.0,
        max_value=1.0,
        value=0.1,
        step=0.05
    )

    st.markdown("---")

    if st.button(
        "Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []
        st.rerun()


# Main page
st.title("💬 Chat with your PDF")

st.caption(
    "Upload your PDF document and ask questions "
    "based on its content."
)

st.markdown("---")


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):

            with st.expander("View Sources"):

                for source in message["sources"]:

                    st.write(
                        f"**Source:** {source['source']}"
                    )

                    page = source["page"]

                    if isinstance(page, int):
                        page = page + 1

                    st.write(f"**Page:** {page}")

                    st.write(
                        f"**Similarity:** {source['score']:.4f}"
                    )

                    st.caption(source["preview"])

                    st.markdown("---")


# Chat input
query = st.chat_input(
    "Ask something about your PDF..."
)


if query:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    with st.chat_message("user"):
        st.markdown(query)

    # Get answer from FastAPI
    with st.chat_message("assistant"):

        try:

            with st.spinner("Searching your documents..."):

                payload = {
                    "query": query,
                    "top_k": top_k,
                    "min_score": min_score
                }

                response = requests.post(
                    f"{API_URL}/api/query",
                    json=payload,
                    timeout=120
                )

                response.raise_for_status()

                result = response.json()

            answer = result["answer"]
            sources = result.get("sources", [])

            st.markdown(answer)

            st.caption(
                f"Confidence score: {result.get('confidence', 0):.4f}"
            )

            if sources:

                with st.expander("View Sources"):

                    for source in sources:

                        st.write(
                            f"**Source:** {source['source']}"
                        )

                        page = source["page"]

                        if isinstance(page, int):
                            page = page + 1

                        st.write(f"**Page:** {page}")

                        st.write(
                            f"**Similarity:** {source['score']:.4f}"
                        )

                        st.caption(source["preview"])

                        st.markdown("---")

            # Save assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": sources
            })

        except requests.RequestException as e:

            error_message = f"Could not connect to RAG API: {e}"

            st.error(error_message)

            st.session_state.messages.append({
                "role": "assistant",
                "content": error_message,
                "sources": []
            })

        except Exception as e:

            error_message = f"Something went wrong: {e}"

            st.error(error_message)

            st.session_state.messages.append({
                "role": "assistant",
                "content": error_message,
                "sources": []
            })
>>>>>>> 26fa6cee85f7843d8891eaf94be529b42ed77408
