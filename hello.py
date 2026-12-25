from google import genai

client = genai.Client()  # reads GEMINI_API_KEY automatically

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Explain what an AI agent is in two sentences.",
)
print(interaction.output_text)