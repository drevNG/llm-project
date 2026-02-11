from openai import OpenAI

# ---------- Load notes from file ----------
def load_notes(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
        return ""

notes_text = load_notes("notes.txt")

# ---------- Create LLM client ----------
client = OpenAI()

system_prompt = (
    "You are a helpful study assistant.\n"
    "The following are the student's notes:\n\n"
    f"{notes_text}\n\n"
    "Use ONLY these notes when answering. "
    "If the answer is not in the notes, say you don't know."
)

messages = [
    {"role": "system", "content": system_prompt}
]

print("Study Assistant with Notes (type 'exit' to quit)\n")

# ---------- Chat loop ----------
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    assistant_reply = response.choices[0].message.content
    print(f"\nAssistant: {assistant_reply}\n")

    messages.append({"role": "assistant", "content": assistant_reply})