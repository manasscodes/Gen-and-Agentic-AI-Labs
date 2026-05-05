from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI

load_dotenv()

model = ChatMistralAI(model="mistral-medium", temperature=0)

response = model.invoke('Write a Poem on AI')

print(response.content)