Fare_per_person = 500
Passengers = 3
Total_fare = Fare_per_person * Passengers 
print(Total_fare)
# The above code calculates the total fare for a group of passengers) The expected result is 1500, The given result is 1500.

Fare_per_person = 500
Passengers = -2
Total_fare = Fare_per_person * Passengers
print(Total_fare)
# The above code calculates the total fare for a group of passengers. The result should not be negative, but the given result is -1000. How can this be fixed?

Fare_per_person = 500
Passengers = -2
Total_fare = Fare_per_person * Passengers
if Total_fare < 0:
    Total_fare = 0
print(Total_fare)
# The above code calculates the total fare for a group of passengers. The expected result is 0, as the total fare cannot be negative. The given result is 0.

def calculate_fare(Fare_per_person, Passengers):
    Total_fare = Fare_per_person * Passengers
    if Total_fare < 0:
        Total_fare = 0
    return Total_fare
print (calculate_fare(500, 2)) # Expected Result: 1500 Result: 1000
print (calculate_fare(200, -7)) # Expected Result: 0 Result: 0