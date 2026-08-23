import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "Evidence@2026")
    MAIL_SERVER = os.getenv("MAIL_SERVER", "smtp.gmail.com")
    MAIL_PORT = int(os.getenv("MAIL_PORT", 587))
    MAIL_USE_TLS = os.getenv("MAIL_USE_TLS", "True").lower() in ["true", "on", "1"]
    MAIL_USERNAME = os.getenv("MAIL_USERNAME", "sudarsonraja0@gmail.com")
    MAIL_PASSWORD = os.getenv("MAIL_PASSWORD", "wliu fzyg tewt eiak")
    MAIL_DEFAULT_SENDER = os.getenv("MAIL_DEFAULT_SENDER", "sudarsonraja0@gmail.com")
    UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "uploads")

    DATABASE = os.getenv("DATABASE", "database.db")