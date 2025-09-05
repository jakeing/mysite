import os

class Config:
    # Database Configuration
    MYSQL_USER = 'jcooper2746'
    MYSQL_PASSWORD = 'rmjdash123'
    MYSQL_HOST = 'jcooper2746.mysql.pythonanywhere-services.com'
    MYSQL_DATABASE = 'jcooper2746$default'
    
    SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DATABASE}?charset=utf8mb4'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_recycle': 280,
        'pool_pre_ping': True
    }
    
    # Security
    SECRET_KEY = 'your-secret-key-change-this-later'
    DELETE_PASSWORD = 'secret123'
    
    # File uploads
    UPLOAD_FOLDER = '/home/jcooper2746/mysite/static/uploads'
    MAX_CONTENT_LENGTH = 10 * 1024 * 1024
    
    # Email (update these with your real email settings)
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'your-email@gmail.com'
    MAIL_PASSWORD = 'your-app-password'
    MAIL_DEFAULT_SENDER = 'your-email@gmail.com'
    
    # Notifications
    REPORT_NOTIFICATION_ENABLED = True
    REPORT_NOTIFICATION_EMAIL = 'your-email@gmail.com'
    REPORT_NOTIFICATION_KEYWORDS = ['report', 'assessment']