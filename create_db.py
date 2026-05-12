# arquivo respoável por ler os documentos, separar em chunks e vetoriza-los

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_google_genai.embeddings import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv();

PATH_PDF = "pdfs"

def create_db():
    # 1 - ler documentos, retornando o texto deles
    documents = read_pdf();
    
    # 2 - separa os documentos em chunks
    chunks = split_chunks(documents);
    
    # 3 - vetoriza os chunks
    vectorize_chunks(chunks);

def read_pdf():
    """
        Função responável por ler os arquivos pdfs dentro da pasta PATH_PDF
        Biblioteca PyPDFDirectoryLoader: a biblioteca respoável por realizar 
            essa ação, ela lê todos os documentos dentro de uma pasta e transforma em texto com a função .load()
    """
    loader = PyPDFDirectoryLoader(PATH_PDF, glob="*.pdf");
    text_documents = loader.load();
    return text_documents;

def split_chunks(documents):
    """
        Função respoável por realizar o split dos documentos lidos anteriormente
    """
    split = RecursiveCharacterTextSplitter(
        chunk_size=1024, # tamanho maximo de um chunk
        chunk_overlap=128, # quantidade de caracteres que estarão sobrepostos nos chunks
        length_function=len, # função utilizada para contar quantidade de caracteres
        add_start_index=True # mapeia os caracteres iniciais e finais de cada chunk - opcional
    );

    chunks = split.split_documents(documents);
    return chunks;

def vectorize_chunks(chunks):
    # embedding = Chroma(
    #     collection_name="RAG_PDF",
    #     embedding_function=GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001"), # verificar os diferentes modelos
    #     persist_directory="db"
    # )
    embedding = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001");
    db = Chroma.from_documents(documents=chunks, embedding=embedding, persist_directory="db");
    # print(db[:3]);

create_db();

