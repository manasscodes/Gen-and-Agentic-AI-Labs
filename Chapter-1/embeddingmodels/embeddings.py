from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview",dimensions=64)

texts = [
    "hello this is manas Kolasakar",
    "I am from Thane",
    "I am Learning LangChain"
]

vectors = embeddings.embed_documents(texts)
print(vectors)
