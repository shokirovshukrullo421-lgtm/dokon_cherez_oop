import csv 
from functions.admin_panel import *
from functions.user_panel import *
USERS="config/users.csv"
def login():
    login=input("Login kiriting: ")
    parol=input("Parol kiriting: ")
    with open(USERS, "r", newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            if row[1] == login and row[2] == parol:
                if row[4] == "True":
                    print("Admin sifatida kirdingiz")
                    admin_panel()
                else:
                    print("User sifatida kirdingiz")
                    user_panel()
                return row[0], row[1], row[3], row[4]   
    