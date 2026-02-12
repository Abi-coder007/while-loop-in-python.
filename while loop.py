# num = int(input("Enter a number between 1 to 10: "))
# while num < 1 or num > 10 :
#     print(f"{num} is not valid ")
#     num = int(input("Enter a number between 1 to 10: "))
#
# print(f"Your number is: {num}")
'''
o/p
Enter a number between 1 to 10: 22
22 is not valid
Enter a number between 1 to 10: 2
Your number is: 2
'''

principle = 0
rate = 0
time = 0

while principle <=0:
    principle = float(input("Enter principle amount: "))
    if principle <= 0:
        print("The principle canot be zero or less than zero ")


while rate <= 0:
    rate = float(input("Enter rate amount: "))
    if rate <= 0:
        print("The rate canot be zero or less than zero ")


while time <= 0:
    time = float(input("Enter time amounts: "))
    if time <= 0:
        print("The time canot be zero or less than zero ")

total = principle * pow((1 + rate / 100) ,time)

print(f"balance after {time} years is ${total:.2f}")



'''

o/p
Enter principle amount: 5000
Enter rate amount: 10
Enter time amounts: 5
balance after 5.0 years is $8052.55
'''


