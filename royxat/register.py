import csv
USERS="config/users.csv"

def register():
    print("Ro'yxatdan o'tish")
    ism=input("Ismingizni kiriting: ")
    login=input("Login kiriting: ")
    with open(USERS, "r", newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] == ism and row[1]==login :
                print("Bu login allaqachon mavjud! Iltimos, boshqa login tanlang.")
                return
    parol=input("Parol kiriting: ")
    with open(USERS, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([ism, login, parol, 0, False])
        print("Ro'yxatdan o'tish muvaffaqiyatli amalga oshirildi!")
    