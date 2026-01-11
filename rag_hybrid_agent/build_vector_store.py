# 1. Updated Imports: Moved to 'langchain_community' and 'langchain_openai'
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from dotenv import load_dotenv
import os
import glob

load_dotenv()

# 2. Modern initialization
# Note: In newer versions, we use the langchain_openai package directly
embeddings = OpenAIEmbeddings(openai_api_key=os.getenv("OPENAI_API_KEY"))

# Collect all text files in a folder
docs = []
for filepath in glob.glob("documents/*.txt"):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
        docs.append(Document(page_content=text, metadata={"source": filepath}))

# Split long documents into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000, chunk_overlap=50)
split_docs = text_splitter.split_documents(docs)

# Create FAISS vector store
vector_store = FAISS.from_documents(split_docs, embeddings)

# Save vector store locally
vector_store.save_local("vectors")

print(f"Vector store built with {len(split_docs)} chunks.")
