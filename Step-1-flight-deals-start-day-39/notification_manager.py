# Since Twilio no longer offers that free messages service unlike 2020, I would be using email notification instead
import smtplib
from dotenv import load_dotenv
import os
from email.message import EmailMessage

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    
    def send_email_notification(self, message_body):
        MY_APP_EMAIL = os.environ["MY_APP_EMAIL"]
        MY_APP_PASSWORD = os.environ["MY_APP_PASSWORD"]
        
        email_msg = EmailMessage()    
        email_msg["Subject"] = "Hey there, here are some very good flight deals you might be interested in"
        email_msg["From"] = MY_APP_EMAIL
        email_msg["To"] = "emzzyoluwole@gmail.com"
        email_msg.set_content(message_body)
        
        message_body = email_msg
        
        with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
            connection.starttls()
            connection.login(MY_APP_EMAIL, MY_APP_PASSWORD)
            connection.send_message(email_msg)