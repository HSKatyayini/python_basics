import random
friends=["alice","bob","carolina","david","charli"]

#1st option
print(random.choice(friends))

#2nd option
random_index=random.randint(0,4)
print(friends[random_index])
