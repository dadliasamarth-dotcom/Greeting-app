import time
name = input("Enter Your Name: ")
hour = int(time.strftime('%H'))
print(hour)

if name == "":
    name = "Sir"

if hour>=0 and hour<12:
    greeting = "Good Morning"
elif hour>=12 and hour<17:
    greeting = "Good Afternoon"
else:
    greeting = "Good Night"

print(f"{greeting}, {name}!")