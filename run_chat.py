# run_chat.py
from src.graph.agent_graph import app

print("Restricted Chatbot (type 'quit' to exit)")
while True:
    q = input("\nYou: ")
    if q.lower() in ["quit", "exit", "bye"]:
        break

    result = app.invoke({"question": q})
    print(f"Bot: {result['answer']}")