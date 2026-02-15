# wait time gets doubled on every attempts and the person can try the max of 5 attempts
import time
wait_time = 1
attempts = 0
max_attempts = 5
while attempts<max_attempts:
    print("for",attempts+1,"attempts","wait time is",wait_time)
    time.sleep(wait_time)
    wait_time*=2 # wait time is getting doubled on every attempt
    attempts+=1
