from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

HuggingFacePipeline.from_model_id(
    model_id="google/gemma-3-27b-it",
    task="text-generation",
    pipeline_kwargs=dict(
        max_new_token=512
        
    )
)

chat_model = ChatHuggingFace(llm=llm)
response = chat_model.invoke("Hello, how are you?")
print(response.content)