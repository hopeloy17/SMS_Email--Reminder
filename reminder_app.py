from datetime import datetime
import time
from time import sleep
import smtplib
from email.message import EmailMessage
import json
import os
import schedulah


reminders = {}
# def load_reminders():
filename = "userTasks.json"

if os.path.exists(filename):
    with open(filename, "r") as f:
        data = json.load(f)
else:
    data = []

# joke = input("""Enter your date and time in this format;
#                     YYYY-MM-DD HH:MM (Yes,there's a single space between the date and time): """)
# joker = datetime.strptime(joke, "%Y-%m-%d %H:%M")
# print(f"You entered {joker}")




# if __name__ == '__main__':
    
            

#connects to the SMTP server and sends email


# date_string = "2025-08-03 11:28:00"
# date_object = datetime.strptime(date_string, "%Y-%m-%d %H:%M:%S")
# print(date_object)

def display_menu():
    print("""Pick the appropriate number for what you want to do
        1. Add Reminder
        2. View Reminder
        3. Edit Reminder
        4. Remove Reminder
        5. Exit
        ----------------------------""")
    
def get_user_choice():
    while True:
        choice = input("So what's the word?: ")
        try:
            choice = int(choice)
            return choice
        except ValueError:
            print("Pick a number please")

def contacter():
    choice = input("What email do you want to recieve the notifiction: ")
    # if choice.lower() == "e":
    #     email = input("What is your email address: ")
    return choice
    # elif choice.lower() == "t":
    #     tele = input("What is your telephone e.g(+1 123 456 7890): ")
    #     return tele
    # elif choice.lower() == "b":
    #     email = input("What is your email address: ")
    #     tele = input("What is your telephone e.g(+1 123 456 7890): ")
    #     both = [email, tele]
    #     return both

def add_reminder(data):
    rem = input("What do you wanna remember: ")
    d_t = input("""Enter your date and time in this format;
30-May-1999-22:30 : """)
    contact = contacter()
    # date_time = datetime.strptime(d_t, "%Y-%m-%d %H:%M")
    data.append({"event":rem, "time":d_t, "contact":contact})
    # tempRem = {len(reminders)+1: [rem, date_time]}
    # data.update(tempRem)
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)
    
def view_reminder(data):
    num = 1
    for task in data:
        print(f"{num}. {task["name"]} at {task["time"]}")
        num+=1
    
def edit_reminder(data):
    while True:
        view_reminder(data)
        choice = input("What reminder do you wanna change? (or type 'q' to quit): ")
        if choice.lower() == "q":
            break
        try:
            choice = int(choice)
            editable = input(f"""Change the description({data[choice-1]["event"]}), pick 'e'
                            Change the time({data[choice-1]["time"]}), pick 't'
                            Change the email({data[choice-1]["contact"]}), pick 'c'
                            pick 'q' to go back and edit a different reminder: """)
            if editable.lower() == "e":
                change = input("Write new description: ")
                data[choice-1]["event"] = change
            elif editable.lower() == "t":
                change = input("Write new time in format;30-May-1999-22:30 : ")
                data[choice-1]["time"] = change
            elif editable.lower() == "c":
                change = input("Write new contact: ")
                data[choice-1]["contact"] = change
            elif editable.lower() == "q":
                continue
            else:
                print("Not an option")
                
            with open(filename, "w") as f:
                json.dump(data, f, indent=4)
            
        except ValueError:
            print("Pick a number fr this time")

def remove_reminder(data):
    while True:
        view_reminder(data)
        removable = input("Select the number of the reminder you want to remove or '0' to quit: ")
        try:
            removable = int(removable)
            if 0 < removable == len(data):
                data = [datum for datum in data if not datum[removable-1]]
            elif removable == 0:
                break
            else:
                print("No Reminder with that position")
        except ValueError:
            print("whatever that is, I don't wanna deal with it")

        with open(filename, "w") as f:
            json.dump(data, f, indent=4)


while True:
    display_menu()
    choice =  get_user_choice()
    if choice == 1:
        add_reminder()
    elif choice == 2:
        view_reminder()
    elif choice == 3:
        edit_reminder()
    elif choice == 4:
        remove_reminder()
    elif choice == 5:
        break
    else:
        print("That is not an option")

