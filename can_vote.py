# check the user can vote or not

user = input("enter your name :")
u_age = int(input("entr a number : "))
if u_age >= 18:
    print(f"{user}you can vote ")
else:
    print(f"{user} you cant vote ")