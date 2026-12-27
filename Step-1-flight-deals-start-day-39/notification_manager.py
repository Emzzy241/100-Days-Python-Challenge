# Since Twilio no longer offers that free messages service unlike 2020, I would be using email notification instead
import smtplib
from dotenv import load_dotenv
import os
from email.message import EmailMessage
from data_manager import DataManager

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def __init__(self):
        self.app_email =  os.environ["MY_APP_EMAIL"]
        self.app_password = os.environ["MY_APP_PASSWORD"]
        self.smtp_address = os.environ["EMAIL_PROVIDER_SMTP_ADDRESS"]
    
    def send_email_notification(self, customer_emails, message_body):
        # MY_APP_EMAIL =
        # MY_APP_PASSWORD = 
        # data_manager = DataManager()
        # customer_emails = data_manager.get_customer_emails()
        
        email_msg = EmailMessage()    
        email_msg["Subject"] = "Hey there, here are some very good flight deals you might be interested in"
        email_msg["From"] = self.app_email
        # for email in customer_emails:
        #     email_msg["To"] = email
        email_msg.set_content(message_body)
        
        message_body = email_msg
        
        with smtplib.SMTP(self.smtp_address, port=587) as connection:
            connection.starttls()
            connection.login(self.app_email, self.app_password)
            for email in customer_emails:
                del email_msg["To"]  # safe even when there is none yet
                email_msg["To"] = email
                connection.send_message(email_msg)