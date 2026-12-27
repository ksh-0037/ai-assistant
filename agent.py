import json
from google import genai
from tools import check_spam, recommend_movies

client = genai.Client()
MODEL = "gemini-3.5-flash-lite"  # use whichever model worked in hello.py

TOOLS = [
    {
        "type": "function",
        "name": "check_spam",
        "description": "Check whether a text message is spam.",
        "parameters": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
    },
    {
        "type": "function",
        "name": "recommend_movies",
        "description": "Suggest movies similar to a movie the user names.",
        "parameters": {
            "type": "object",
            "properties": {"movie": {"type": "string"}},
            "required": ["movie"],
        },
    },
]
FUNCTIONS = {"check_spam": check_spam, "recommend_movies": recommend_movies}


def ask(question, previous_id=None):
    next_input = question

    for _ in range(5):  # safety limit
        interaction = client.interactions.create(
            model=MODEL, input=next_input, tools=TOOLS,
            previous_interaction_id=previous_id)
        previous_id = interaction.id

        calls = [s for s in interaction.steps if s.type == "function_call"]
        if not calls:
            return interaction.output_text, previous_id

        next_input = []
        for call in calls:
            print("Using tool:", call.name, call.arguments)
            output = FUNCTIONS[call.name](**call.arguments)
            next_input.append({
                "type": "function_result",
                "name": call.name,
                "call_id": call.id,
                "result": [{"type": "text", "text": json.dumps(output)}],
            })

    return "Sorry, I couldn't finish that.", None


if __name__ == "__main__":
    previous_id = None
    while True:
        question = input("You: ")
        if question.lower() == "quit":
            break
        answer, previous_id = ask(question, previous_id)
        print("Agent:", answer)