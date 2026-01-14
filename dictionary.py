# ***Syntax of dictionary in python***

programming_dictionary={
    "Bug":"bug means an error in a program that prevents the program from running as expected.",
    "Loop":"The action of doing something over and over again.",
    "Function":"A piece of code that you can easily call over and over again."
}
print(programming_dictionary)

# *** accessing elements from the dictionary***
print(programming_dictionary["Bug"])
print(programming_dictionary["Loop"])
print(programming_dictionary["Function"])

# ***Inserting the element to dictionary***
programming_dictionary["Error"]="Something went wrong in the programm."
print(programming_dictionary)


#*** Editing an element in a dictionary
programming_dictionary["Bug"]="A moth in your computer."
print(programming_dictionary)


#*** Wipe an existing dictionary
programming_dictionary={}
print(programming_dictionary)



