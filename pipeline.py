from langchain_community.document_loaders import PyPDFLoader
from langchain_experimental.text_splitter import SemanticChunker 
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings
from langchain_ollama import OllamaLLM
import tempfile
import os


#to load and store data from pdf
class RAGPIPELINE:
    def __init__(self, embedding_model='dengcao/Qwen3-Embedding-4B:Q4_K_M', llm_model='qwen2.5:7b'):
        self.embedding_model = embedding_model
        self.llm_model = llm_model
        self.vectordb=None
        self.llm=OllamaLLM(model=self.llm_model)
        self.embed=OllamaEmbeddings(model=self.embedding_model) #embedding model, change here if different model
        
    
    def _pdf_process(self,file): 
        if file is not None:
            with tempfile.NamedTemporaryFile(delete=False,suffix=".pdf") as tf: #storing as temp file cos pypdf doesn't like taking a actual file
                tf.write(file.read())
                tf_path=tf.name
            loader=PyPDFLoader(tf_path) 
            documents=loader.load()
            os.unlink(tf_path)
            return documents
        else:
            return None


    #function to chunk the data read from the pdf
    #we are using a two layer recursive+semantic chunking here, the first layer is recursive
    # and the second layer is semantic chunking, this is done to ensure that the chunks are of a manageable size and contain relevant information

    def _chunk(self,documents): #to chunk the data read 
        recursive_splitter=RecursiveCharacterTextSplitter(chunk_size=2000, chunk_overlap=200) #chunking strategy here 
        coarse=recursive_splitter.split_documents(documents)
        semantic=SemanticChunker(self.embed,min_chunk_size=800,breakpoint_threshold_amount=0.7,breakpoint_threshold_type="percentile") 
        text=semantic.split_documents(coarse)
        return text



    #vector db to store the embeddings, here we are using FAISS
    def _create_vectordb(self,text): #stores the embeddings in a db (chroma used here)
        vectordb = FAISS.from_documents(text, self.embed) #the vector db
        return vectordb

    # Function to retrieve relevant chunks based on the query
    # This function uses the vector database to find the most relevant chunks based on the query

    def _retrieval(self,query): 
        results=self.vectordb.similarity_search_with_relevance_scores(query,k=3) #finds distance between vectors and returns the closest ones, k is the number of results returned
        return results

    # Function to ingest the documents
    # This function processes the PDF file, chunks the data, and creates the vector database
    def injest_documents(self,file): #function to ingest the documents
        documents=self._pdf_process(file) #process the pdf file
        if documents is None:
            return False #if no documents are found, return False
        text=self._chunk(documents) #chunk the data read
        self.vectordb=self._create_vectordb(text)
        return True
    
    
        
    # Function to generate a response using the LLM
    # This function takes the retrieved chunks and the query, and generates a response using the LLM
    # More context can cost more tokens, so we are using the top 3 results here
    # You can change the number of results returned by changing the k value in the retrieval function
    
    def ask(self,query): 
        results=self._retrieval(query)
        if not results: #if no results are found, return None   
            return "Please injust a document first",None
        context="\n\n".join(doc.page_content for doc, _ in results)
        prompt = f"""Answer the following question using the context below:

    Question: {query}

    Context:
    {context}

    Answer:"""

        response=self.llm.invoke(prompt)
        return response
