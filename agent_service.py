# import openai_service
# import todo_service
#
#
# def run_agent(query):
#     # שלב א': שולחים ל-GPT שיבין מה המשתמש רוצה
#     # (בהמשך נשדרג את זה ל-Function Calling מלא)
#     ai_message = openai_service.get_chat_with_tools(query, tools)
#
#     # שלב ב': מחזירים את התשובה למשתמש
#     return ai_response
import todo_service


def run_agent(query):
    query = query.lower()

    # חיפוש מילת מפתח להוספה
    if "תוסיף" in query or "add" in query:
        # חילוץ שם המשימה (בצורה פשוטה מאוד)
        title = query.replace("תוסיף", "").replace("משימה", "").strip()
        if not title:
            title = "משימה חדשה"
        result = todo_service.add_task(title=title)
        return f"בוצע בחינם! הוספתי את המשימה: {result['title']}"

    # חיפוש מילת מפתח להצגה
    elif "תראה" in query or "show" in query or "tasks" in query:
        tasks = todo_service.get_tasks()
        if not tasks:
            return "רשימת המשימות ריקה."
        return f"הנה המשימות שלך: {tasks}"

    # חיפוש מילת מפתח למחיקה
    elif "תמחק" in query or "delete" in query:
        # ננסה למצוא מספר בטקסט
        import re
        numbers = re.findall(r'\d+', query)
        if numbers:
            task_id = int(numbers[0])
            todo_service.delete_task(task_id)
            return f"משימה מספר {task_id} נמחקה."
        return "לא אמרת לי איזו משימה למחוק."

    return "אני סוכן במצב 'חינם'. נסה לומר: 'תוסיף משימה לקנות חלב' או 'תראה לי משימות'."