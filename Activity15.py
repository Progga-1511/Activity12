age=int(input("Enter your age: "))
if age<10:
    print("You are less than 10 years old. You are a child.")
elif age>=10 and age<15:
    print("You are less that 15 years old. You are a child")
elif age>=15 and age<18:
    print("You are less that 18 years old. You are a child.")
elif age>=18 and age <25:
    print("You are less that 25 years old. You are an adult.")
else:
    print("You are over 25 years old.")