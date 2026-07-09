def add_Contact():
    Name = str(input(" ↪ Enter name ->  "))
    Number = int(input(" ↪ Enter your number ->  "))
    Address = str(input(" ↪ Enter your address ->  "))

    with open("Contact_Book.csv","a") as f:
        f.write(f"{Name},{Number},{Address}\n")

        print("📍Contact added successfully...✓")

def view_Contact():
    try:
        with open("Contact_Book.csv", "r") as f:
            data = f.readlines()

        if len(data) <= 1:
            print("No Contact records found")
            return

        print("\nName | Number | Address")
        print("-------------------------")

        for line in data[1:]:
            name, number, address = line.strip().split(",")
            print(f"{name} | {number} | {address}")

    except FileNotFoundError:
        print("File not found. Add Contact first.")

def search_Contact():
    name_search = input(" ↪ Enter name -> ").strip()

    try:
        with open("Contact_Book.csv", "r") as f:
            data = f.readlines()

        found = False

        for line in data[1:]:   # skip header
            name, number, address = line.strip().split(",")

            # remove extra spaces before comparing
            if name.strip() == name_search:
                print(f"Found -> {name} | Number -> {number} | Address -> {address}")
                found = True
                break

        if not found:
            print("Not found such contact in system")

    except FileNotFoundError:
        print("File not found. Please add contact first.")   

def delete_Contact():
    name_delete = input(" ↪ Enter name to delete -> ")
    try:
        with open ("Contact_Book.csv", "r") as f:
            data = f.readlines()

            new_data = []
            new_data.append(data[0])

            found = False

            for line in data[1:]:
                name, number, address = line.strip().split(",")

                if name == name_delete:
                    found = True
                    continue   # skip this line (delete)

                new_data.append(line)
        with open ("Contact_Book.csv","w") as f:
            f.writelines(new_data)

            if found:
                print("Deleted Successfully ✓")  
            else:
                print("Contact not found")  
    except FileNotFoundError:
        print("File not found please mention the specified Contact")                    



def main():
    while True:
        print("\n--- Contact Book System ---\n")
        print("1. Add Contact")
        print("2. View Contact")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_Contact()
        elif choice == "2":
            view_Contact()
        elif choice == "3":
            search_Contact()
        elif choice == "4":
            delete_Contact()    
        elif choice == "5":
            print("Bye thanks to use our system. See you again 😊")
            break    
        else:
            print("Invalid choice")  
main() 