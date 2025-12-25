from langchain_ollama import ChatOllama

model = ChatOllama(
    model="deepseek-r1:1.5b",
    validate_model_on_init=True,
    reasoning=True
)

message = [
    ("human", "What is Langchain?"),
]

print("Reasoning Model output:\n")

for chunk in model.stream(message):
    print(chunk.text, end="")
