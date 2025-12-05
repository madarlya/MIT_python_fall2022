
## **4. Temperature Category (Nested Conditionals)**

"""Ask for a temperature (float).
Print:

* `"freezing"` if < 0
* `"cold"` if 0–15
* `"warm"` if 16–29
* `"hot"` if 30–40
* `"too hot"` if > 40

Must use **nested** `if` statements, not just an `elif` chain.

---"""

temp = float(input("enter a tempratuare : "))

if temp >0:
    if temp <= 15:
        print("cold")
    elif temp > 15 and temp <=29:
        print("warm")
    elif temp > 29 and temp <= 40:
        print("hot")
    else:
        print("to hot")
elif temp == 0:
    print("freezing")
else:
    print("temprature is in minus")