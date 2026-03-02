from config.csv_yaratish import *
from config.menus import *
from royxat.register import *
from royxat.login import *
init_users_file()
init_products_file()
init_data_file()    
while True:
    print(auth_menu)
    choice=input(">>>")
    if choice=="1":
        register()
    elif choice=="2":
        login()
    elif choice=="3":
        print("Chiqish amalga oshirildi!")
        break