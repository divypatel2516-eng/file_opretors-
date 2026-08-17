'''Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.'''
from datetime import datetime
import os

FILE_NAME = "journal_entries.txt"
 def add_entry():
     entry = input("\nEnter your journal entry:\n")
     stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
 
     with open(FILE_NAME, "a", encoding="utf-8") as file:
         file.write("[" + stamp + "]\n")
         file.write(entry + "\n")
         file.write("--------------------------------\n")
 
     print("\nEntry added successfully!")
 
 
 def view_entries():
     if not os.path.exists(FILE_NAME):
         print("\nError: The journal file does not exist. "
               "Please add a new entry first.")
         return
 
     with open(FILE_NAME, "r", encoding="utf-8") as file:
         data = file.read()
 
     if not data.strip():
         print("\nNo journal entries found. Start by adding a new entry!")
         return
 
     print("\nYour Journal Entries:")
     print("--------------------------------")
     print(data, end="")
 
 
 def search_entry():
     if not os.path.exists(FILE_NAME):
         print("\nError: The journal file does not exist. "
               "Please add a new entry first.")
         return
 
     word = input("\nEnter a keyword or date to search: ").strip()

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        lines = file.readlines()

    matches = []
    entry = []

    for line in lines:
        if line.startswith("["):
            entry = [line]
        else:
            entry.append(line)

            if line.startswith("--------------------------------"):
                text = "".join(entry)

                if word.lower() in text.lower():
                    matches.append(text)

                entry = []

    if matches:
        print("\nMatching Entries:")
        print("--------------------------------")
        for item in matches:
            print(item, end="")
    else:
        print("\nNo entries were found for the keyword:", word + ".")


def delete_entries():
    if not os.path.exists(FILE_NAME):
        print("\nNo journal entries to delete.")
        return

    answer = input(
        "\nAre you sure you want to delete all entries? (yes/no): "
    ).lower().strip()

    if answer == "yes":
        os.remove(FILE_NAME)
        print("\nAll journal entries have been deleted.")
    elif answer == "no":
        print("\nDeletion cancelled.")
    else:
        print("\nPlease enter yes or no.")


def menu():
    while True:
        print("\nWelcome to Personal Journal Manager!")
        print("Please select an option:")
        print()
        print("1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for an Entry")
        print("4. Delete All Entries")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            search_entry()
        elif choice == "4":
            delete_entries()
        elif choice == "5":
            print("\nThank you for using Personal Journal Manager. Goodbye!")
            break
        else:
            print("\nInvalid option. Please select a valid option from the menu.")


if __name__ == "__main__":
