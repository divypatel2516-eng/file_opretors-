PR. 6 - Personal Journal Manager

Introduction

This is a simple Python file-handling project for storing and managing
personal journal entries. It uses a text file and provides options to
add, view, search and delete entries.

Objectives

• Understand file handling in Python.
• Write and append data to a text file.
• Read information from a file.
• Search saved text.
• Check whether a file exists.
• Delete a file.
• Handle a missing journal file.
• Create a menu-driven program.
• Use functions to organize the program.

Concepts Used

File Handling

The program uses open() with append ("a") and read ("r") modes.

File Existence

os.path.exists() checks whether the journal file is available before
reading, searching or deleting it.

Date and Time

datetime.now() records the date and time when an entry is added.

Searching

The search option checks a keyword or date without considering
uppercase/lowercase differences.

Functions

The program is divided into:

• add_entry()
• view_entries()
• search_entry()
• delete_entries()
• menu()

Assumptions

1. The journal file is named journal_entries.txt.
2. The file is kept in the same working folder as the Python program.
3. A journal entry is entered as text.
4. Each new entry receives the current date and time.
5. Search accepts a keyword or date and is case-insensitive.
6. Deleting entries requires the user to type yes.
7. The program is intended for Python 3 and can be run in IDLE.
8. The dates in the practical’s sample are examples; the program uses
the actual current date and time when an entry is created.

Menu

```text
Welcome to Personal Journal Manager!
Please select an option:

1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit
```

Sample Input and Output

Add

```text
Enter your choice: 1

Enter your journal entry:
Today was a productive day. I learned about file handling in Python.

Entry added successfully!
```

View

```text
Enter your choice: 2

Your Journal Entries:
--------------------------------
[2024-12-25 10:00:00]
Today was a productive day. I learned about file handling in Python.
--------------------------------
```

The real timestamp will depend on when the entry is created.

Search

```text
Enter your choice: 3

Enter a keyword or date to search: productive

Matching Entries:
--------------------------------
[2024-12-25 10:00:00]
Today was a productive day. I learned about file handling in Python.
--------------------------------
```

Delete

```text
Enter your choice: 4

Are you sure you want to delete all entries? (yes/no): yes

All journal entries have been deleted.
```

File Not Found

If option 2 or 3 is selected before an entry has been added:

```text
Error: The journal file does not exist. Please add a new entry first.
```

Invalid Input

For example, if 6 is entered:

```text
Invalid option. Please select a valid option from the menu.
```

Exit

```text
Enter your choice: 5

Thank you for using Personal Journal Manager. Goodbye!
```

How to Run in Python IDLE

1. Open Python IDLE.
2. Select File -> New File.
3. Enter the program code.
4. Save it as personal_journal_manager.py.
5. Press F5 or choose Run -> Run Module.
6. Use options 1 to 5 in the Python Shell.

journal_entries.txt is created automatically after the first entry.

GitHub Repository Structure

```text
PR-6-Personal-Journal-Manager/
|
|-- personal_journal_manager.py
|-- README.md
`-- journal_entries.txt
```
