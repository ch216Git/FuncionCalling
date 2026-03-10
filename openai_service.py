import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_chat_with_tools(query, tools):
    """שליחת השאלה ל-GPT יחד עם רשימת הכלים (הפונקציות)"""
    response = client.chat.completions.create(
        model="gpt-4o",  # ודאי שיש לך גישה למודל זה, אם לא שדרגי ל-gpt-4-turbo
        messages=[
            {"role": "system", "content": "אתה עוזר אישי לניהול משימות. עליך להשתמש בפונקציות כדי לעזור למשתמש."},
            {"role": "user", "content": query}
        ],
        tools=tools,
        tool_choice="auto"
    )
    return response.choices[0].message