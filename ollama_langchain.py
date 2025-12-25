from langchain_ollama import ChatOllama

model = ChatOllama(
    model="gemma3:1b",
    validate_model_on_init=True
)

message = [
    ("human", "What is Langchain?"),
]

# Getting reponse through Langchain and Ollama call
print("Normal Response:\n", model.invoke(message))