import smtplib
from email.mime.text import MIMEText
import tkinter as tk
from tkinter import messagebox


SENDER_EMAIL = "garar9774@gmail.com"
APP_PASSWORD = "rhbw psea vzve jzvt"


def send_email():
    receiver = receiver_entry.get()
    subject = subject_entry.get()
    body = body_text.get("1.0", tk.END)

    if receiver.strip() == "" or subject.strip() == "" or body.strip() == "":
        messagebox.showerror("Error", "Please fill all fields.")
        return

    try:
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = SENDER_EMAIL
        msg["To"] = receiver

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, APP_PASSWORD)
            server.send_message(msg)

        messagebox.showinfo("Success", "Email sent successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to send email:\n{e}")


root = tk.Tk()
root.title("Email Sender App")
root.geometry("400x450")
root.resizable(False, False)

tk.Label(root, text="Receiver Email:").pack()
receiver_entry = tk.Entry(root, width=40)
receiver_entry.pack(pady=5)


tk.Label(root, text="Subject:").pack()
subject_entry = tk.Entry(root, width=40)
subject_entry.pack(pady=5)


tk.Label(root, text="Message:").pack()
body_text = tk.Text(root, width=40, height=10)
body_text.pack(pady=5)

send_button = tk.Button(root, text="Send Email", width=20, command=send_email)
send_button.pack(pady=20)

root.mainloop()
