from datetime import datetime


# joke = input("""Enter your date and time in this format;
#                     YYYY-MM-DD HH:MM (Yes,there's a single space between the date and time): """)
# joker = datetime.strptime(joke, "%Y-%m-%d %H:%M")
# print(f"You entered {joker}")

# from datetime import datetime

# date_string = '2025-08-22 22:10'
# date_format = '%Y-%m-%d %H:%M'

# # The strptime() method parses a string into a datetime object
# datetime_object = datetime.strptime(date_string, date_format)

# print(datetime_object)


# tm = "30-May-2025-12:30"
# # timeFormat = "%d %B %Y %H:%M"
# date = datetime.strptime(tm, "%d-%b-%Y-%H:%M")
# real_date = date.strftime("%Y-%m-%d-%H:%M")

# print(real_date)

tm = "30-August-2025-14:45"
date = datetime.strptime(tm, "%d-%B-%Y-%H:%M")
sch_date = date.strftime("%Y-%m-%d-%H:%M")

sent = False
while not sent:
    locale_date = datetime.now()
    if locale_date.strftime("%Y-%m-%d-%H:%M") == sch_date:
        # with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        #     smtp.login(sender, password)
        #     smtp.send_message(msg)

        sent = True
        print("successful!")