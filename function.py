def greet():
    print("Hello all!")
    print("What do you do?")
    print("isn't the weather nice!")
greet()

def greet_with_name(name):
    print(f"hello {name}")
    print(f"What do you do {name}?")
    print(f"Nice to meet you,{name}")
greet_with_name("Angela")

def greet_with(name,location):
    print(f"Hello {name},{location}")
    print(f"What do you do {name}?")
    print(f"Your location is {location}")
greet_with(name="Angela",location="Benagluru")