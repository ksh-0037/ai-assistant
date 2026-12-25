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


def ask(question):
    next_input = question
    previous_id = None

    for _ in range(5):  # safety limit
        interaction = client.interactions.create(
            model=MODEL, input=next_input, tools=TOOLS,
            previous_interaction_id=previous_id)

        calls = [s for s in interaction.steps if s.type == "function_call"]
        if not calls:
            return interaction.output_text

        results = []
        for call in calls:
            print("Using tool:", call.name, call.arguments)
            output = FUNCTIONS[call.name](**call.arguments)
            results.append({
                "type": "function_result",
                "name": call.name,
                "call_id": call.id,
                "result": [{"type": "text", "text": json.dumps(output)}],
            })
        next_input = results
        previous_id = interaction.id

    return "Sorry, I couldn't finish that."


if __name__ == "__main__":
    while True:
        question = input("You: ")
        if question.lower() == "quit":
            break
        print("Agent:", ask(question))