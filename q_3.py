## **3. Simple Login System (No Loops)**
"""
Ask the user for:

* a username
* a password

If the username is `"admin"` **and** the password is `"12345"`, print `"Access granted"`.
Otherwise print `"Access denied"`.

---"""

username = input("enter a username : ")
password = input("enter a password : ")

if username == "admin" and password == "12345":
    print("access granted ")
else:
    print("access denied")
