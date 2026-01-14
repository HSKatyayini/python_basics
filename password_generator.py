import random
letters=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o',
         'p','q','r','s','t','u','v','w','x','y','z' ,'A','B','C','D',
         'E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S',
         'T','U','V','W','X','Y','Z']
numbers=['1','2','3','4','5','6','7','8','9','0']
special_character=['!','@','#','$','%','^','&','*','(',')','-','+']
print("Welcome to the password generator")
user_letter=int(input("How many letters would you like in your password?\n "))
user_number=int(input("How many numbers would you like in your password?\n "))
user_special=int(input("How many special characters would you like in your password?\n "))
#-------------------Easy level-------------------
#password=" "
#for i in range(0,user_letter):
#    password += random.choice(letters)
#for i in  range(0,user_number):
#   password += random.choice(numbers)
#for i in range(0,user_special):
#    password+=random.choice(special_character)
#print(f"Your password is: {password}")

#--------------------Hard level-------------------

password_list=[]
for i in range(0,user_letter):
    password_list.append(random.choice(letters))
for i in range(0,user_number):
    password_list.append(random.choice(numbers))
for i in range(0,user_special):
    password_list.append(random.choice(special_character))
print(password_list)
random.shuffle(password_list)
print(password_list)
password = ""
for char in password_list:
    password+=char
print(f"Your password is: {password}")




