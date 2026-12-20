from data import data
from random import randint

higher_lower_art='''
██╗  ██╗ ██╗  ██████╗  ███████╗ ██████╗
██║  ██║ ██║ ██╔════╝  ██╔════╝ ██╔══██╗
███████║ ██║ ██║  ███╗ █████╗   ██████╔╝
██╔══██║ ██║ ██║   ██║ ██╔══╝   ██╔══██╗
██║  ██║ ██║ ╚██████╔╝ ███████╗ ██║  ██║
╚═╝  ╚═╝ ╚═╝  ╚═════╝  ╚══════╝ ╚═╝  ╚═╝

██╗      ██████╗  ██╗    ██╗ ███████╗ ██████╗
██║     ██╔═══██╗ ██║    ██║ ██╔════╝ ██╔══██╗
██║     ██║   ██║ ██║ █╗ ██║ █████╗   ██████╔╝
██║     ██║   ██║ ██║███╗██║ ██╔══╝   ██╔══██╗
███████╗╚██████╔╝ ╚███╔███╔╝ ███████╗ ██║  ██║
╚══════╝ ╚═════╝   ╚══╝╚══╝  ╚══════╝ ╚═╝  ╚═╝
'''
vs_art = '''
██╗   ██╗ ███████╗
██║   ██║ ██╔════╝
╚██╗ ██╔╝ ███████╗
 ╚████╔╝  ╚════██║
  ╚██╔╝   ███████║
   ╚═╝    ╚══════╝
'''

print(higher_lower_art)

def option():
    random_num = randint(0,19)
    name = data[random_num]['name']
    follower = data[random_num]['follower_count']
    job = data[random_num]['description']
    country = data[random_num]['country']
    return f"{name}, a {job}, from {country}", follower




round = 0
score = 0
lost=False
used_loser =[]
person1 , follower1 = option()
person2 , follower2 = option()
print(person1)
print(vs_art)
print(person2)
while lost == False:
    while person1 in used_loser:
        person1 , follower1 = option()
    while person2 in used_loser:
        person2 , follower2 = option()
    while person2==person1 :       
        person2 , follower2 = option()

    user_answer = input("who has more followers? Type 'A' or 'B': ").lower()
    while user_answer not in ("a","b"):
        user_answer = input("Wrong input, Type 'A' or 'B': ").lower()
    if follower1>follower2:
        correct_answer = "a"
    elif follower1<follower2:
        correct_answer = "b"
    
     
    if user_answer == correct_answer:
        score+=1
        print(f"You're right! Current score: {score}")
        if follower1>follower2:
            used_loser.append(person2)
            person2 , follower2 = option()
            while follower2==follower1:
                person2 , follower2 = option()
            print(person1)
            print(vs_art)
            print(person2)
        elif follower1<follower2:
            used_loser.append(person1)
            person1 , follower1 = option()
            while follower2==follower1:
                person1 , follower1 = option() 
            print(person2)
            print(vs_art)
            print(person1)       
    elif user_answer != correct_answer:
        print(f"You lost! final score: {score}")
        lost=True
