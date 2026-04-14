import os
from dotenv import load_dotenv
from groq import Groq
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

#load_env
load_dotenv()

client = Groq(api_key = os.getenv("GROQ_API_KEY"))

#Embeddings
embedding = HuggingFaceEmbeddings(model_name = 'all-miniLM-L6-v2')

#load vector DB
vector_db = FAISS.load_local('vectorstore',
                             embedding,
                            allow_dangerous_deserialization=True
)

#RAG FUNCTION

def ask_rag(question):
    #1.Retriev similar chunks
    docs = vector_db.similarity_search(question, k = 3)

    context = "\n\n".join([doc.page_content for doc in docs])
    #2.send to LLM
    print(context)
    prompt = f"""
    Answer the question using only the below context

    Context:
    {context}

    question:
    {question}
    """
    response = client.chat.completions.create(
    model = "llama-3.1-8b-instant",
    messages = [{'role' : "user",
                 'content' : prompt}
                ]
    )



    return response.choices[0].message.content

if __name__ == "__main__":
    while True:
        q = input("You: ")
        if q.lower() == 'exit':
            print('BaByeeeeeeeeeeeeeeeeeeee')
            break
        print("AI: ",ask_rag(q), "\n")






 