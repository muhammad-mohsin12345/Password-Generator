import random
import string

def password_banao(length, use_upper, use_numbers, use_symbols):
    # Characters ki list
    characters = string.ascii_lowercase  # a-z

    if use_upper == "y":
        characters += string.ascii_uppercase  # A-Z

    if use_numbers == "y":
        characters += string.digits  # 0-9

    if use_symbols == "y":
        characters += string.punctuation  # !@#$%^&*

    # Password generate karo
    password = ""
    for i in range(length):
        password += random.choice(characters)

    return password


def strength_check(password):
    strength = 0
    if any(c.islower() for c in password):
        strength += 1
    if any(c.isupper() for c in password):
        strength += 1
    if any(c.isdigit() for c in password):
        strength += 1
    if any(c in string.punctuation for c in password):
        strength += 1

    if strength == 1:
        return "🔴 Kamzor (Weak)"
    elif strength == 2:
        return "🟡 Theek Hai (Medium)"
    elif strength == 3:
        return "🟢 Acha (Strong)"
    else:
        return "💪 Bohot Mazboot (Very Strong)"


print("╔══════════════════════════════════╗")
print("║   MUHAMMAD MOHSIN PASSWORD       ║")
print("║         GENERATOR  🔐            ║")
print("╚══════════════════════════════════╝")

while True:
    print("\n===== MAIN MENU =====")
    print("1. Naya Password Banao")
    print("2. Password Ki Strength Check Karo")
    print("3. Multiple Passwords Banao")
    print("4. Bahar Jao (Exit)")

    choice = input("\nOption choose karo: ")

    if choice == "1":
        print("\n--- NAYA PASSWORD ---")
        length = int(input("Password kitna lamba chahiye? (8-50): "))

        if length < 8 or length > 50:
            print("❌ 8 se 50 ke beech likho!")
            continue

        upper = input("Capital letters chahiye? (y/n): ").lower()
        numbers = input("Numbers chahiye? (y/n): ").lower()
        symbols = input("Symbols (!@#$) chahiye? (y/n): ").lower()

        password = password_banao(length, upper, numbers, symbols)
        strength = strength_check(password)

        print("\n✅ Tumhara Password:")
        print("━" * 40)
        print(f"🔑 {password}")
        print("━" * 40)
        print(f"Strength: {strength}")

    elif choice == "2":
        print("\n--- STRENGTH CHECK ---")
        my_password = input("Password likho: ")
        strength = strength_check(my_password)
        print(f"Strength: {strength}")

    elif choice == "3":
        print("\n--- MULTIPLE PASSWORDS ---")
        count = int(input("Kitne passwords chahiye? (1-10): "))
        length = int(input("Har password kitna lamba? (8-50): "))
        upper = input("Capital letters? (y/n): ").lower()
        numbers = input("Numbers? (y/n): ").lower()
        symbols = input("Symbols? (y/n): ").lower()

        print(f"\n✅ {count} Passwords:")
        print("━" * 40)
        for i in range(count):
            pwd = password_banao(length, upper, numbers, symbols)
            print(f"{i+1}. {pwd}")
        print("━" * 40)

    elif choice == "4":
        print("\nShukriya! Allah Hafiz! 👋")
        break

    else:
        print("❌ Galat option! Dobara try karo.")