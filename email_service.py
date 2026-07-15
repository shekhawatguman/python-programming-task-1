# email_service.py

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ==========================
# Configure Your Email
# ==========================

EMAIL_ADDRESS = "your_email@gmail.com"
APP_PASSWORD = "your_16_character_app_password"


def send_email(receiver_email, subject, message):
    """
    Sends an email using Gmail SMTP.

    Parameters:
        receiver_email (str): Recipient email address
        subject (str): Email subject
        message (str): Email body

    Returns:
        bool: True if email sent successfully, False otherwise
    """

    try:
        # Create email message
        msg = MIMEMultipart()
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = receiver_email
        msg["Subject"] = subject

        msg.attach(MIMEText(message, "plain"))

        # Connect to Gmail SMTP server
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()

        # Login
        server.login(EMAIL_ADDRESS, APP_PASSWORD)

        # Send Email
        server.sendmail(
            EMAIL_ADDRESS,
            receiver_email,
            msg.as_string()
        )

        server.quit()

        print("Email sent successfully!")

        return True

    except Exception as e:
        print("Error sending email:")
        print(e)
        return False


# ==========================
# Test the module
# ==========================

if __name__ == "__main__":

    receiver = input("Receiver Email: ")

    subject = input("Subject: ")

    message = input("Message: ")

    success = send_email(receiver, subject, message)

    if success:
        print("Done!")
    else:
        print("Failed!")







EMAIL_ADDRESS = "your_email@gmail.com"
APP_PASSWORD = "your_app_password"
