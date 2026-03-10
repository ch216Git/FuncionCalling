from fastapi import FastAPI
from pydantic import BaseModel
import todo_service
import agent_service  # <-- הוספנו את הייבוא של הסוכן

app = FastAPI()

# הגדרת המודל לקבלת נתונים מהלקוח
class UserRequest(BaseModel):
    query: str

@app.get("/")
def read_root():
    return {"status": "מערכת ניהול המשימות פעילה"}

@app.post("/message")
async def handle_message(request: UserRequest):
    # כאן החלפנו את הודעת הניסיון בהפעלה אמיתית של הסוכן!
    response = agent_service.run_agent(request.query)
    return {"response": response}

@app.get("/tasks")
def get_all_tasks():
    return todo_service.get_tasks()