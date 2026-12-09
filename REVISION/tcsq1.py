"""PROBLEM STATEMENT
    A  parking system calculates fines based on the number of hours
    a vehicle is parked given an integer hours representing parking duration"""

"""Fine rules:time less than 2 hours fine 100,>=2 and <=5 fine 50, fine more than 5 hours the fine is 20"""


hours = int(input())

if hours<=2:
    print(100)
elif hours<=5:
    print(50)
else:
    print(20)    
