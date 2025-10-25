from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Notification Service", version="1.0.0")

class EmailNotification(BaseModel):
    to_email: str
    subject: str
    message: str

class TelegramNotification(BaseModel):
    chat_id: str
    message: str

class BudgetAlert(BaseModel):
    user_id: str
    category: str
    spent: float
    limit: float

@app.get("/")
def read_root():
    return {"message": "Notification Service is running"}

@app.post("/notifications/email")
def send_email(notification: EmailNotification):
    # В реальном проекте здесь была бы интеграция с SMTP
    print(f"📧 Email to {notification.to_email}: {notification.subject}")
    print(f"Message: {notification.message}")
    return {"status": "sent", "type": "email", "to": notification.to_email}

@app.post("/notifications/telegram")
def send_telegram(notification: TelegramNotification):
    # В реальном проекте здесь была бы интеграция с Telegram Bot API
    print(f"📱 Telegram to {notification.chat_id}: {notification.message}")
    return {"status": "sent", "type": "telegram", "to": notification.chat_id}

@app.post("/notifications/budget-alert")
def send_budget_alert(alert: BudgetAlert):
    message = f"🚨 Budget alert! Category '{alert.category}': {alert.spent}/{alert.limit}"
    
    # Логика отправки уведомлений
    print(f"Budget Alert for user {alert.user_id}: {message}")
    
    return {
        "status": "alert_sent", 
        "user_id": alert.user_id,
        "message": message
    }