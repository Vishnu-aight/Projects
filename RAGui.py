import streamlit as st
from pipeline import RAGPIPELINE
import time

st.set_page_config(page_title="RAG Pipeline", layout="wide")

st.title("RAG Pipeline")
st.markdown("This is a simple RAG pipeline to process PDF documents and answer questions based on their content.")

if st.session_state.get("pipeline") is None:
    progress_bar = st.progress(0, 'Initializing RAG Pipeline...')
    time.sleep(1)  # Simulate some delay for initialization
    st.session_state.pipeline = RAGPIPELINE()
    progress_bar.progress(100, 'RAG Pipeline Initialized!')
    time.sleep(1)  # Simulate some delay for completion
    progress_bar.empty()
    
if "processed_file_name" not in st.session_state:
    st.session_state.processed_file_name = None
    
file= st.file_uploader("Upload a PDF document", type="pdf")

if file is not None:
    if st.session_state.processed_file_name != file.name:
        progress_bar = st.progress(0, 'Initializing Document Ingestion...')
        
        progress_bar.progress(0, 'Ingesting Document...')
        time.sleep(1)  # Simulate some delay for ingestion
        success=st.session_state.pipeline.injest_documents(file)
        if success:
            st.session_state.processed_file_name = file.name
            st.success("Document ingested successfully!")
        else:
            st.error("Failed to ingest document. Please try again.")
        progress_bar.progress(100, 'Document Ingested Successfully!')
        time.sleep(1)  # Simulate some delay for completion
        progress_bar.empty()
            

    query = st.text_input("Ask a question about the document:")
    if 'processed_file_name' in st.session_state and st.session_state.processed_file_name == file.name:
        if st.button("Submit Question") and query:
            time.sleep(1)
            with st.spinner("Processing..."):
                try:
                    response= st.session_state.pipeline.ask(query)
                    if response:
                        st.write("### Answer:")
                        st.write(response)
                        time.sleep(1)  # Simulate some delay for completion
                    else:
                        st.error("No relevant information found. Please try a different question.")
                    
                except Exception as e:
                    st.error(f"An error occurred while retrieving the answer: {e}")
                    
            
            
st.sidebar.header("About")
st.sidebar.info(
    "This application is a demonstration of a Retrieval-Augmented Generation (RAG) "
    "pipeline built from scratch using LangChain and local models via Ollama. "
    "It showcases the ability to create powerful, private AI tools that run entirely on your own machine."
)
st.sidebar.header("Project Files")
st.sidebar.markdown("""
- **`app.py`**: This Streamlit user interface.
- **`pipeline.py`**: The main `RAGPipeline` class that handles the AI logic.
- **`requirements.txt`**: The list of necessary Python libraries.
""")