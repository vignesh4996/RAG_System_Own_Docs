from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

with open('.\data\sample.txt','r') as f:
    text = f.read()
    print(text)


# Chunking:
splitter = CharacterTextSplitter(
    chunk_size = 200,
    chunk_overlap=50
)

chunks = splitter.split_text(text)
print("These are the chunks ----------------",chunks)
#Embeddings
embedding = HuggingFaceEmbeddings(model_name = 'all-MiniLM-L6-v2')

#Store in vector DB
vector_db = FAISS.from_texts(chunks,embedding = embedding)

#Save DB
vector_db.save_local('vectorstore')

print("✅ Data ingested successfully")

