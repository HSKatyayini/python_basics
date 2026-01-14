def format_name(first_name,last_name):
    """ Take a first name and last name and return a formatted string """
    format_first_name=first_name.title()
    format_last_name=last_name.title()
    return f"{format_first_name}{format_last_name}"

formated_string=format_name("Katya","yini")
print(formated_string)
print(format_name("katya","yini"))


#*** Passing function as parameter to another function
def function1(text):
    return text+text
def function2(text):
    return text.title()
output=function2(function1("hello"))
print(output)