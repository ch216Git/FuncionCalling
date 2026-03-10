# רשימת המשימות שלנו (בסיס נתונים זמני בזיכרון)
tasks = []

def get_tasks():
    """מחזיר את כל המשימות"""
    return tasks

def add_task(title, description=None, task_type="כללי", start_date=None, end_date=None):
    """מוסיף משימה חדשה לרשימה"""
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "type": task_type,
        "start_date": start_date,
        "end_date": end_date,
        "status": "במתנה"
    }
    tasks.append(task)
    return task

def update_task(task_id, **kwargs):
    """מעדכן משימה קיימת לפי ה-ID שלה"""
    for task in tasks:
        if task["id"] == task_id:
            for key, value in kwargs.items():
                if value is not None:
                    task[key] = value
            return task
    return None

def delete_task(task_id):
    """מוחק משימה מהרשימה"""
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return {"message": "המשימה נמחקה בהצלחה"}