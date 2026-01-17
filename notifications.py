import notify2
import json

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

with open("config.json", "r") as f:
    config = json.load(f)

API_KEY = config["API_KEY"]

smtp_server = config["email"]["smtp_server"]
port = 587
username = config["email"]["username"]
password = config["email"]["password"]

sender_email = config["email"]["sender_email"]
receiver_email = config["email"]["receiver_email"]

def send_email(stock, drop_percentage):
    if receiver_email == "your_own_mail@example.com":
        return

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = f"./stock: {stock} info update"

    body = f"{stock} has fell for {drop_percentage} over the past month."
    msg.attach(MIMEText(body, 'plain'))

    try:
        with smtplib.SMTP(smtp_server, port) as server:
            server.starttls()
            server.login(username, password)
            server.sendmail(sender_email, receiver_email, message.as_string())
            print("Email sent successfully!")
    except Exception as e:
        print(f"An error occurred: {e}")

def notify_user(stock, percentage_change):
    notify2.init("Stock Monitor")
    notification = notify2.Notification(
        f"{stock} Alert",
        f"{stock} has dropped by {percentage_change:.2f}% in the last month."
    )
    notification.show()
