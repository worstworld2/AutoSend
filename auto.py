from email.message import EmailMessage
import smtplib
import mimetypes
password = ""
email = ""
command = ""
receiver_email = ""
subject = ""
message = ""
answer = ""
answer_2 = ""
def start():
    if email == "":
        enter_email()
        print()
    print(f"Your current email: {email}")
    print(f"Your app password: {password}")
    print("C to change to email ")
    print("Q to send an email")
    wait(command)
def wait(command):
    global email
    command = input("Enter command: ")
    if command == "C":
        email = ""
        start()
    elif command == "Q":
        send_email(answer)
    else:
        print()
        print("Invalid command")
        print()
        wait(command)
def enter_email():
    global email
    global password
    email = input("Enter email: ")
    password = input("Enter the app password associated with your gmail: ")
def send_email(answer):
    receiver_email = input("Enter email recipient: ")
    subject = input("Subject: ")
    message = input("Message: ")
    ask_attachment()
    answer = answer_2
    if answer == "Y":
            try:
                filename = input("Input file name (must be within the same folder of this script): ")
                mime_type, _ = mimetypes.guess_type(filename)
                if mime_type:
                    maintype, subtype = mime_type.split('/')
                else:
                    maintype, subtype = 'application', 'octet-stream'
                msg = EmailMessage()
                msg['Subject'] = subject
                msg['From'] = email
                msg['To'] = receiver_email
                msg.set_content(message)
                with open(filename, 'rb') as f:
                    file_data = f.read()
                msg.add_attachment(
                    file_data,
                    maintype=maintype,
                    subtype=subtype,
                    filename=filename
                )
                with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                    smtp.login(email, password)
                    smtp.send_message(msg)
                print()
                print("Email sent successfully")
                print()
                start()
            except:
                print()
                print("An error occured, make sure your app password matches your email.")
                print()
                start()
    else:
        try:
            msg = EmailMessage()
            msg['Subject'] = subject
            msg['From'] = email
            msg['To'] = receiver_email
            msg.set_content(message)
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(email, password)
                smtp.send_message(msg)
            print()
            print("Email sent successfully")
            print()
            start()
        except:
            print()
            print("An error occured, make sure your app password matches your email.")
            print()
            start()
def ask_attachment():
    global answer_2
    answer_2 = input("Send an attachment? (Y/N):  ")
    if answer_2 == "Y":
        pass
    elif answer_2 == "N":
        pass
    else:
        ask_attachment()
start()
