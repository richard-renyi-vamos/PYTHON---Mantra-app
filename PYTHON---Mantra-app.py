import random import time import os

FILE_NAME = "mantras.txt"

Load mantras from file

def load_mantras(): if not os.path.exists(FILE_NAME): return [] with open(FILE_NAME, "r", encoding="utf-8") as f: return [line.strip() for line in f if line.strip()]

Save mantras to file

def save_mantras(mantras): with open(FILE_NAME, "w", encoding="utf-8") as f: f.write("\n".join(mantras))

Display menu

def menu(): print("\n🌸 Mantra App 🌸") print("1. Add a mantra") print("2. Show all mantras") print("3. Show random mantra") print("4. Repeat a mantra for meditation") print("5. Exit")

Repeat mantra with pause

def meditate(mantra, repeats=5, delay=2): print(f"\n🧘 Repeating mantra: {mantra}\n") for i in range(repeats): print(f"{i+1}. {mantra}") time.sleep(delay)

Main program

def main(): mantras = load_mantras()

while True:
    menu()
    choice = input("Choose an option: ").strip()

    if choice == "1":
        new_mantra = input("Enter your mantra: ").strip()
        if new_mantra:
            mantras.append(new_mantra)
            save_mantras(mantras)
            print("✅ Mantra added!")

    elif choice == "2":
        print("\n📜 Your Mantras:")
        for idx, m in enumerate(mantras, 1):
            print(f"{idx}. {m}")

    elif choice == "3":
        if mantras:
            print("\n✨ Random Mantra:")
            print(random.choice(mantras))
        else:
            print("⚠️ No mantras saved yet.")

    elif choice == "4":
        if mantras:
            mantra = random.choice(mantras)
            meditate(mantra)
        else:
            print("⚠️ No mantras available to meditate.")

    elif choice == "5":
        print("🌼 Goodbye! Stay peaceful.")
        break

    else:
        print("❌ Invalid choice, try again.")

if name == "main": main()

