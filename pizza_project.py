print("Welcome to Python Pizza Delivery")
size=input("Enter the size of the pizza:S,M OR L:?")
pepperoni=input("Do you want pepperoni on your pizza?Y or N:")
extra_cheese=input("Do you want extra cheese on your pizza?Y or N:")
bill=0
if size=='S':
    bill+=15
elif size=='M':
    bill+=20
elif size=='L':
    bill+=30
else:
    print("You typed wrong input")
if pepperoni=='Y':
    if size=='S':
        bill+=2
    else:
        bill+=3
if extra_cheese=='Y':
    bill+=1
print(f"Your final bill is {bill}")