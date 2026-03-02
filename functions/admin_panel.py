import csv
from config.menus import *

def admin_panel():
    while True:
        print(admin_auth_menu)
        choice=input(">>>")
        if choice=="1":
            print("dokonga kirdingiz")
            while  True:
                print(admin_dokon_menu)
                choice=input(">>>")
                if choice=="1":
                    print("Mahsulot qo'shish")
                elif choice=="2":
                    print("Mahsulotlarni ko'rish")
                elif choice=="3":
                    print("Mahsulotlarni o'chirish")
                elif choice=="4":
                    print("userlarni ko'rish")
                elif choice=="5":
                    print("xarid tarixi")
                elif choice=="6":
                    print("Chiqish amalga oshirildi!")
                    break
                else:
                    print("Noto'g'ri tanlov! Iltimos, qayta urinib ko'ring.")
        elif choice=="2":
            print("balansga kirdingiz")
            while True:
                print(admin_balans_menu)
                choice=input(">>>")
                if choice=="1":
                    print("balansni ko'rish")
                elif choice=="2":
                    print("balansga pul qoshish")
                elif choice=="3":
                    print("userlarga pul otkazish")
                elif choice=="4":
                    print("admin qoshish")
                elif choice=="5":
                    print("Chiqish amalga oshirildi!")
                    break
                else:
                    print("Noto'g'ri tanlov! Iltimos, qayta urinib ko'ring.")
        elif choice=="3":
            print("Chiqish amalga oshirildi!")
            break
        else:
            print("Noto'g'ri tanlov! Iltimos, qayta urinib ko'ring.")