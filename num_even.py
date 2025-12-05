# check a number is even or odd

num = int(input("enter a number : "))
if num > 0:
    if num % 2 == 0:
        print ("even")
    else:
        print("odd")
else:
    print("you entered a negative number")