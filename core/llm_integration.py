import google.generativeai as genai
from utils.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

# Correct Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")

conversation_history = []

def ask_llm(prompt, remember=True):
    try:
        if remember:
            conversation_history.append({"role": "user", "content": prompt})

        context = "\n".join(
            [f"{msg['role'].capitalize()}: {msg['content']}" for msg in conversation_history]
        )

        response = model.generate_content(context)
        answer = response.text.strip()

        if remember:
            conversation_history.append({"role": "assistant", "content": answer})

        return answer
    except Exception as e:
        return f"Gemini error: {e}"


def summarize_with_gemini(raw_text, query=""):
    try:
        prompt = f"""
        I searched the web for: {query}.
        Here is the raw information:\n{raw_text}\n
        Summarize this and give me a clear, useful answer in simple language.
        """
        return ask_llm(prompt)
    except Exception as e:
        return f"Gemini summarization error: {e}"
