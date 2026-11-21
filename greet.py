from datetime import datetime
name = input("Who are you? ")
time = datetime.now().hour
if time >= 5 and time < 12:
    print(f"Good Morning, {name}!")
elif time >= 12 and time < 17:
    print(f"Good Afternoon, {name}!")    
elif time >= 17 and time < 21:
    print(f"Good Evening, {name}!")
else:
    print(f"Good Night, {name}!")        

