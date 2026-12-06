import os

# show all files
for fisier in ["users.txt", "produse.txt", "comenzi.txt"]:
    print(f"\n===== {fisier} =====")
    if os.path.exists(fisier):
        with open(fisier) as f:
            print(f.read())
    else:
        print("Nu exista inca. Ruleaza intai: python3 main.py")
