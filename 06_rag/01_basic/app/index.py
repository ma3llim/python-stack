from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import JinaEmbeddings

pdf_path = Path(__file__).parent / "data" / "sample.pdf"

# PDF Loader
loader = PyPDFLoader(str(pdf_path))
docs = loader.load()

# Split the documents into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)
chunks = text_splitter.split_documents(docs)

# Embedding
embeddings = JinaEmbeddings(
    session=None,
    jina_api_key="YOUR_JINA_API_KEY",
    model_name="jina-embeddings-v2-base-en",  # default
)