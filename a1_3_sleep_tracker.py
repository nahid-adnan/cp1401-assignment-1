"""
CP1401 2026 TR1 Assignment 1
Program 3 – Sleep Tracker
Name: B M NAHID HASAN
Date started: 04/03/2026

Pseudocode:

RECOMMENDED_SLEEP_PER_NIGHT = 8
NUM_NIGHTS = 5
MIN_HOURS = 0
MAX_HOURS = 24
print "Sleep Tracker"

total_sleep = 0
for night from 1 to NUM_NIGHTS
     print "Night", night,"hours sleep:"
     get hours_slept
     while hours_slept < MIN_HOURS or hours_slept > MAX_HOURS
           print "Invalid number of hours."
           print "Night", night, "hours sleep:"
           get hours_slept
     total_sleep = total_sleep + hours_slept

recommended_total = RECOMMENDED_SLEEP_PER_NIGHT * NUM_NIGHTS
sleep_debt = recommended_total - total_sleep

print "Recommended total sleep is:", recommended_total
print "Your total hours of sleep:", total_sleep

if total_sleep < recommended_total
     print "Your sleep debt over this time is:", sleep_debt
else
     print "You are getting enough sleep. Keep it up!"


Explanation: I used a 'for' loop for the 5 nights because the number of iterations is fixed and known. I used a 'while'
loop for error-checking because it is an indefinite repetition as we don't know how many times the user will enter an
invalid number. I used an 'if-else' decision to check if total sleep hour is less than recommended sleep hour to check
whether someone is getting enough sleep or there is a sleep debt.

"""

# Number of nights, Minimum and Maximum Hours

RECOMMENDED_SLEEP_PER_NIGHT = 8
NUM_NIGHTS = 5
MIN_HOURS = 0
MAX_HOURS = 24
print("Sleep Tracker")

# Sleep data iterations for error checking

total_sleep = 0
for night in range(1, NUM_NIGHTS + 1):
    hours_slept = float(input(f"Night {night} hours sleep: "))

# Validate the data is within acceptable range for indefinite iterations

    while hours_slept < MIN_HOURS or hours_slept > MAX_HOURS:
        print("Invalid number of hours.")
        hours_slept = float(input(f"Night {night} hours sleep: "))

    total_sleep += hours_slept

# Determine recommended total and sleep debt

recommended_total = RECOMMENDED_SLEEP_PER_NIGHT * NUM_NIGHTS
sleep_debt = recommended_total - total_sleep

# Display Recommended sleep Hours and total hours of sleep as output

print(f"\nRecommended total sleep is: {recommended_total}")
print(f"Your total hours of sleep : {total_sleep}")

# Compare sleep hour with recommended sleep Hours and comment about sleep Hour

if total_sleep < recommended_total:
    print(f"Your sleep debt over this time is: {sleep_debt}")
else:
    print("You are getting enough sleep. Keep it up!")


