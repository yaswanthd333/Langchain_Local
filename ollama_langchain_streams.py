from langchain_ollama import ChatOllama

model = ChatOllama(
    model="gemma3:1b",
    validate_model_on_init=True
)

message = [
    ("human", "What is Langchain?"),
]


print("Streams Concept Response Going token by token:\n")

for chunk in model.stream(message):
    print(chunk.text, end="")

# Stream concept usage and then printing the whole response at once
stream = model.stream(message)
full = next(stream)
for chunk in stream:
    full += chunk
print("\nPrinting whole response at once: by taking the chunks from stream\n",full)