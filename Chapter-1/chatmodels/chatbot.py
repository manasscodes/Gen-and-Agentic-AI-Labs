from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI

load_dotenv()

model = ChatMistralAI(model="mistral-medium", temperature=0)

messages = [

]

print("Chatbot started. Type 'quit' or 'exit' to end.")
print("="*50)
while True:
    prompt = input("You: ")
    messages.append(prompt)
    if(prompt == 'quit' or prompt == 'exit'):
        break
    response = model.invoke(prompt)
    messages.append(response.content)
    print("AI: ", response.content)
    print("\n")