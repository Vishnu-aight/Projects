# Streamlit RAG Pipeline with Local LLMs

This project is a simple yet powerful Retrieval-Augmented Generation (RAG) pipeline built with Python. It uses local language models via Ollama and a Streamlit user interface to allow you to "chat with your documents." You can upload a PDF, and the application will answer your questions based on its content, running entirely on your own machine for complete privacy.

## Demo

<img width="2559" height="879" alt="image" src="https://github.com/user-attachments/assets/61d5b420-acea-4805-adf7-710c8e8297c1" />


## Features

-   **PDF Document Upload**: Easily upload PDF files through the web interface.
-   **Local AI Processing**: All processing is done locally using Ollama, ensuring your data remains private.
-   **Question & Answering**: Ask questions in natural language about the content of the uploaded document.
-   **Advanced Text Chunking**: Uses a two-layer strategy (`RecursiveCharacterTextSplitter` followed by `SemanticChunker`) for effective context retrieval.

## Technology Stack

-   **Framework**: [Streamlit](https://streamlit.io/)
-   **LLM & Embeddings**: [Ollama](https://ollama.com/)
    -   **LLM Model**: `qwen2.5:7b`
    -   **Embedding Model**: `dengcao/Qwen3-Embedding-4B:Q4_K_M`
-   **Core AI Logic**: [LangChain](https://www.langchain.com/)
-   **Vector Store**: [FAISS](https://github.com/facebookresearch/faiss) (Facebook AI Similarity Search)
-   **PDF Loading**: `PyPDFLoader`

## Setup and Installation

Follow these steps to set up and run the project on your local machine.

### 1. Prerequisites

-   **Ollama**: You must have Ollama installed and running. You can download it from [ollama.com](https://ollama.com/).

### 2. Clone the Repository

```bash
# Replace 'your-username' and 'your-repo-name' with your actual GitHub details
git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
cd your-repo-name
```

### 3. Pull the Ollama Models

Open your terminal and pull the required models. This might take some time depending on your internet connection.

```bash
ollama pull qwen2.5:7b
ollama pull dengcao/Qwen3-Embedding-4B:Q4_K_M
```

### 4. Install Python Dependencies

Install all the necessary Python libraries using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

## Usage

Once the setup is complete, you can run the Streamlit application.

1.  **Run the App**:
    ```bash
    # Make sure you are in the project's root directory
    streamlit run RAGui.py
    ```

2.  **Interact with the UI**:
    -   Your browser should open to the application's local URL.
    -   Upload a PDF file using the file uploader.
    -   Wait for the ingestion process to complete.
    -   Type your question into the text input box.
    -   Click "Submit Question" to receive an answer.

## Project Structure

```
.
├── .gitignore          # Files to be ignored by Git
├── RAG.drawio          # Diagram of the pipeline architecture
├── RAGui.py            # The main Streamlit application UI
├── pipeline.py         # Contains the core RAGPIPELINE class and logic
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

## License

This project is not currently licensed for public use. The author reserves all rights.

