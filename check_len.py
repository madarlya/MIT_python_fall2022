# check if the entered password length is >= 8

password = input("enter a password : ")
count = len(password)

if count>=8:
    print("your pass length is good to security")
else:
    print("should increase len of psss to incerease security")