import time
from idlelib.debugobj import myrepr

my_time = int(input("Enter your time in seconds : "))

for x in range(my_time,0,-1):
    sec = x % 60 ## gives remainder like 3605/60 give 5 remained which mean 05 seconds
    min = int(x/60) % 60 ## % 60 ensures minutes stay within 0–59.
    hours = int(x/3600)
    print(f"{hours:02}:{min:02}:{sec:02}") ## {hours:02} → means format number to 2 digits, with leading zero if needed
    time.sleep(1) ## duration of printing output like 1 sec b/w 1 AND 2 sec if time.sleep(3) -> time of printing the output b/w 1 and 2 sec is 3 sec

print("Time's Up")
