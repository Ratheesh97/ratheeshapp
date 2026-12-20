import os

# Intentional Security Hotspot: Hardcoded Password (SonarQube will catch this!)
DB_PASSWORD = "Admin@12345_SecretPassword"

def calculate_discount(price, discount):
    if price < 0:
        return 0
    # Intentional Duplicate / Unused variable (Code Smell)
    temp_val = 100
    final_price = price - (price * discount / 100)
    return final_price

if _name_ == "_main_":
    print("App Started...")
    print("Final Price:", calculate_discount(500, 10))
