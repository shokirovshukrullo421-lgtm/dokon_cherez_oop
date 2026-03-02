import csv
import os
USERS="config/users.csv"
PRODUCTS="config/products.csv"
DATA="config/data.csv"
ADMIN_PAROL="admin123"
ADMIN_LOGIN="admin"
def init_users_file():
    if not os.path.exists(USERS):
        with open(USERS, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["name", "login", "parol, balans, check"])
            writer.writerow(["admin", ADMIN_LOGIN, ADMIN_PAROL, 0, True])
def init_products_file():
    if not os.path.exists(PRODUCTS):
        with open(PRODUCTS, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["kategoriya", "name", "price", "miqdori"])
def init_data_file():
    if not os.path.exists(DATA):
        with open(DATA, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([ "name","login", "royxat", "total_price" ])
            
            