
"""
CP1401 2026 TR1 Assignment 1
Program 1 – Pizza Pay Calculator
Name: B M NAHID HASAN
Date started: 04/03/2026

Pseudocode:

PAY_PER_TRIP = 1.45
PAY_PER_MIN = 0.95
print "Warm pizza pay calculator"

get trips_count
get minutes_count

trips_pay = trips_count * PAY_PER_TRIP
minutes_pay = minutes_count * PAY_PER_MIN

total_pay = trips_pay + minutes_pay
print trips_pay, minutes_pay, total_pay to two decimal places


Explanation: I used a simple I.P.O sequence pattern where the sequence follows input, processing and output pattern.
I used f-strings for presenting the output to two decimal points.

"""

# Fixed rate for the number of delivery and delivery time

PAY_PER_TRIP = 1.45
PAY_PER_MIN = 0.95
print("Warm Pizza Pay Calculator")

# Number of trips and minutes

trips_count = int(input("   Number of trips: "))
minutes_count = int(input(" Number of minutes: "))

# payment components and total payment

trips_pay = trips_count * PAY_PER_TRIP
minutes_pay = minutes_count * PAY_PER_MIN
total_pay = trips_pay + minutes_pay

# Display outputs to two decimal places

print(f" For {trips_count} trips, your pay is: ${trips_pay:.2f} ")
print(f" For {minutes_count} minutes, your pay is: ${minutes_pay:.2f} ")
print(f" Your total pay is ${total_pay:.2f}")
