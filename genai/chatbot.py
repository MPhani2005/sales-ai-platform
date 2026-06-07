import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Ensure the repository root is on sys.path when running as a script.
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

load_dotenv()

try:
    from groq import Groq
except Exception:
    Groq = None

from storage.db import read_from_db


def get_groq_client():
    if Groq is None:
        return None
    try:
        return Groq(api_key=os.getenv("GROQ_API_KEY"))
    except Exception:
        return None


def get_data_summary():
    df = read_from_db("sales_data")
    summary = {
        "total_orders": len(df),
        "total_revenue": round(df['revenue'].sum(), 2),
        "avg_order_value": round(df['revenue'].mean(), 2),
        "top_5_states": df.groupby('customer_state')['revenue']
                          .sum()
                          .sort_values(ascending=False)
                          .head(5)
                          .to_dict(),
        "date_range": {
            "start": str(df['order_purchase_timestamp'].min()),
            "end": str(df['order_purchase_timestamp'].max())
        }
    }
    return str(summary)

def _fallback_answer(question: str, summary: str) -> str:
    question_lower = question.lower()
    if "most revenue" in question_lower and "state" in question_lower:
        df = read_from_db("sales_data")
        top_state = df.groupby('customer_state')['revenue'].sum()
        if top_state.empty:
            return "There is no state revenue data available."
        top_state = top_state.sort_values(ascending=False).head(1)
        state = top_state.index[0]
        revenue = round(top_state.iloc[0], 2)
        return f"{state} generated the most revenue, contributing ${revenue}."
    if "total revenue" in question_lower:
        df = read_from_db("sales_data")
        return f"The total revenue is ${round(df['revenue'].sum(), 2)}."
    if "average order" in question_lower or "avg order" in question_lower:
        df = read_from_db("sales_data")
        return f"The average order value is ${round(df['revenue'].mean(), 2)}."
    return (
        "Groq is unavailable, so here is the data summary instead:\n"
        f"{summary}"
    )


def ask_groq(question: str):
    print("Groq is thinking...")
    data_context = get_data_summary()
    client = get_groq_client()
    if client is None:
        print("Warning: Groq client unavailable, using local fallback.")
        return _fallback_answer(question, data_context)

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": """You are an expert data analyst assistant.
                    Answer questions based only on the provided sales data.
                    Give clear, concise business insights."""
                },
                {
                    "role": "user",
                    "content": f"""Here is the sales data summary:
{data_context}

Question: {question}

Give a short, clear business insight answer."""
                }
            ],
            temperature=0.3,
            max_tokens=512
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Warning: Groq API call failed ({e}). Using local fallback.")
        return _fallback_answer(question, data_context)

if __name__ == "__main__":
    print("Sales AI Chatbot (Powered by Groq) Ready!")
    print("Type 'quit' to exit\n")
    while True:
        question = input("Ask a question: ")
        if question.lower() == 'quit':
            break
        answer = ask_groq(question)
        print(f"\n💡 Groq: {answer}\n")