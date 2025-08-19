from datetime import datetime
import time
from time import sleep
import smtplib
from email.message import EmailMessage


reminders = {}
# def load_reminders():


# joke = input("""Enter your date and time in this format;
#                     YYYY-MM-DD HH:MM (Yes,there's a single space between the date and time): """)
# joker = datetime.strptime(joke, "%Y-%m-%d %H:%M")
# print(f"You entered {joker}")




if __name__ == '__main__':
    print_time = "18:36:00"
    sender = "hopeloy16@gmail.com"
    recipient = "je38@calvin.edu"
    password = "lopq llha lnex zrrs"

#creates the email message
    msg = EmailMessage()
    msg["Subject"] = "Hope the Tech Guru"
    msg["From"] = sender
    msg["To"] = recipient
    msg.set_content(f"""Dear Josh,
                Hope just wants to remind you at {print_time} that he appreciates you!""")
    sent = False
    while not sent:
        locale_time = time.localtime()
        curr_time = time.strftime("%H:%M:%S", locale_time)
        if curr_time == print_time:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
                smtp.login(sender, password)
                smtp.send_message(msg)
            sent = True
            print("successful!")
        sleep(1)
            

#connects to the SMTP server and sends email


# date_string = "2025-08-03 11:28:00"
# date_object = datetime.strptime(date_string, "%Y-%m-%d %H:%M:%S")
# print(date_object)

# def display_menu():
#     print("""Set/edit a reminder easily by picking the appropriate number 
#         1. Add Reminder
#         2. View Reminder
#         3. Edit Reminder
#         4. Remove Reminder
#         5. Exit
#         ----------------------------""")
    
# def get_user_choice():
#     choice = input("So what's the word?: ")
#     try:
#         choice = int(choice)
#         return choice
#     except ValueError:
#         print("Pick a number please")

def contacter():
    choice = input("Choose between email(e) of telephone(t) to get your reminder, or b for both: ")
    if choice.lower() == "e":
        email = input("What is your email address: ")
        return email
    elif choice.lower() == "t":
        tele = input("What is your telephone e.g(+1 123 456 7890): ")
        return tele
    elif choice.lower() == "b":
        email = input("What is your email address: ")
        tele = input("What is your telephone e.g(+1 123 456 7890): ")
        both = [email, tele]
        return both

def add_reminder(reminders):
    rem = input("What do you wanna remember: ")
    d_t = input("""Enter your date and time in this format;
                    YYYY-MM-DD HH:MM : """)
    contact = contacter()
    # date_time = datetime.strptime(d_t, "%Y-%m-%d %H:%M")
    data.append({"event":rem, "time":d_t, "contact":contact})
    tempRem = {len(reminders)+1: [rem, date_time]}
    reminders.update(tempRem)
    
# def view_reminder():
#     for key, value in reminders.items():
#         print(f"{key}. {value[0]} at {value[1]}")
    
# while True:
#     # display_menu()
#     # choice =  get_user_choice()
#     if choice == 1:
#         add_reminder()
#     elif choice == 2:
#         view_reminder()
#     elif choice == 3:
#         edit_reminder()
#     elif choice == 4:
#         remove_reminder()
#     elif choice == 5:
#         break
#     else:
#         print("That is not an option")

