import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "Evidence@2026")
    RESEND_API_KEY = os.getenv("RESEND_API_KEY")
    RESEND_FROM_EMAIL = os.getenv("RESEND_FROM_EMAIL", "onboarding@resend.dev")
    UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "uploads")

    DATABASE = os.getenv("DATABASE", "database.db")
