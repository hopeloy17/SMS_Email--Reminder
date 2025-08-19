import json
import os

filename = "userTasks.json"

if os.path.exists(filename):
    with open(filename, "r") as f:
        data = json.load(f)
else:
    data = []

for task in data:
    if task["time"] ==  curr_time:
        print(f"do {task["name"]}")
time.sleep(1)

with open(filename, "w") as f:
    json.dump(data, f, indent=4)

num = 1
for task in data:
    print(f"{num}. {task["name"]} at {task["time"]}")
    num+=1


