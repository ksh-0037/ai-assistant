# 🤖 AI Assistant

An AI agent that decides which tool to use to answer your question. It uses my own two deployed ML apps as tools.

**🔗 Live demo:** https://ai-assistant-y2zd.onrender.com/
*(Free hosting, so the first answer can take a couple of minutes.)*

## What it can do
- Check whether a message is spam ([spam-classifier](https://github.com/ksh-0037/spam-classifier))
- Suggest similar movies ([movie-recommender](https://github.com/ksh-0037/movie-recommender))

## How it works
1. Your question goes to a Gemini model, along with a description of each tool
2. The model chooses a tool and its input
3. The Python code calls that app's API
4. The result goes back to the model, which writes the answer

The loop is limited to 5 rounds.

## Tech Stack
Python, Gemini API, FastAPI, HTML/JavaScript, Render

## Run Locally
Set the `GEMINI_API_KEY` environment variable, then:
```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

## Limitations
- No memory of earlier questions
- Depends on free-tier limits and on both apps being awake
- The model can make mistakes
- Don't enter private information

## Author
**Kshitija Raskar**, [@ksh-0037](https://github.com/ksh-0037)
