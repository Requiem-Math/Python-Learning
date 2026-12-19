first = input("Enter your first name:")
second = input("Enter your second name:")
idnumber = input("Enter your student ID number")
a = first[:3]
b = second[:3]
c = idnumber[-3:]
login_name = a + b + c
print("Your system login name is", login_name)