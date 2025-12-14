from dotenv import load_dotenv
import os

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

from langchain.agents import create_agent

agent = create_agent(
    model="groq:llama-3.1-8b-instant",
    tools=[],
    system_prompt= "You are a helpful chat assistant. Be clear and concise in your responses." \
                  " Always provide accurate information based on the user's queries." \
                  " Understand the user's intent and respond appropriately."
)

# result = agent.invoke(
#     {
#         "messages" : [
#             {"role": "user", "content": "What is the capital of France?"}]
#     }
# )

# print(result['messages'][1].content)

# CLI Chatbot with chat history

# Chat history to maintain context
chat_history = []

print("Welcome to the Groq LLM Chatbot! Type 'bye' or 'exit' to quit.")

# Chat loop
while True:
    user_input = input("You: ".strip())

    if user_input.lower() in ['bye', 'exit']:
        print("Chatbot: Goodbye!")
        break

    # Append user message to chat history
    chat_history.append({"role": "user", "content": user_input})

    # Invoke the agent with chat history
    result = agent.invoke(
        {
            "messages": chat_history
        }
    )

    bot_response = result['messages'][-1].content
    print(f"Chatbot: {bot_response}")

    # Append bot response to chat history
    chat_history.append({"role": "assistant", "content": bot_response})
