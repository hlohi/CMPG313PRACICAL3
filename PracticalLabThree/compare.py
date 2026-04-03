from eliza import eliza_chat
from transformers import pipeline

# Load LLM
chatbot = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-1.5B-Instruct",
    max_new_tokens=60
)

def llm_response(user_input):
    prompt = f"User: {user_input}\nBot:"
    response = chatbot(prompt)
    return response[0]["generated_text"].replace(prompt, "").strip()

print("=== ELIZA vs LLM Comparison ===")
print("Type 'quit' to stop.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        break

    eliza_reply = eliza_chat(user_input)
    llm_reply = llm_response(user_input)

    print(f"ELIZA: {eliza_reply}")
    print(f"LLM: {llm_reply}\n")