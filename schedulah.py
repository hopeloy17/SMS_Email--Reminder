import json
import os
from datetime import datetime
from time import sleep
import smtplib
from email.message import EmailMessage
import pytz
import tzlocal

filename = "userTasks.json"

if os.path.exists(filename):
    with open(filename, "r") as f:
        data = json.load(f)
else:
    data = []

# for task in data:
#     if task["time"] ==  curr_time:
#         print(f"do {task["name"]}")
# time.sleep(1)

# with open(filename, "w") as f:
#     json.dump(data, f, indent=4)







timezone = tzlocal.get_localzone()
locale_date = datetime.now(timezone)
print(locale_date)



def main():
    for task in data:
        recipient = task["contact"]
        sender = "hopeloy16@gmail.com"
        password = "lopq llha lnex zrrs"

        #creates the email message
        msg = EmailMessage()
        msg["Subject"] = task["event"]
        msg["From"] = sender
        msg["To"] = recipient
        msg.set_content(f"""Dear WhoeverYouAre,
                    Hope just wants to remind you that it's time for your event;
                     {task["event"]} at {task["time"]}""")

        tm = task["time"]
        date = datetime.strptime(tm, "%d-%B-%Y-%H:%M")
        sch_date = date.strftime("%Y-%m-%d-%H:%M")

        sent = False
        while not sent:
            locale_date = datetime.now()
            if locale_date.strftime("%Y-%m-%d-%H:%M") == sch_date:
                with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
                    smtp.login(sender, password)
                    smtp.send_message(msg)
                sent = True
                print("successful!")
    sleep(1)