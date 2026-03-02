import csv 
from config.menus import *
USERS="config/users.csv"
PRODUCTS="config/products.csv"
DATA="config/data.csv"
def user_panel():
    print("user panelga xush kelibsiz!")
    while True:
        print(user_auth_menu)
        Choice=input(">>>")
        if Choice=="1":
            print("dokonga kirdingiz")
            while  True:
                print(user_dokon_menu)
                choice=input(">>>")
                if choice=="1":
                    print("savatga mahsulot qo'shish")
                elif choice=="2":
                    print("savatni ko'rish")
                elif choice=="3":
                    print("savatni tahrirlash")
                elif choice=="4":
                    print("Chiqish amalga oshirildi!")
                    break
                else:
                    print("Noto'g'ri tanlov! Iltimos, qayta urinib ko'ring.")
        elif Choice=="2":
            while True:
                print(user_balans_menu)
                choice=input(">>>")
                if choice=="1":
                    print("balansni ko'rish")
                elif choice=="2":
                    print("balansga pul qoshish")
                elif choice=="3":
                    print("userlarga pul otkazish")
                elif choice=="4":
                    print("Chiqish amalga oshirildi!")
                    break
                else:
                    print("Noto'g'ri tanlov! Iltimos, qayta urinib ko'ring.")
        elif Choice=="3":
            break
        else:
            print("Noto'g'ri tanlov! Iltimos, qayta urinib ko'ring.")