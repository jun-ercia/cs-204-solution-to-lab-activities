# ============================================================
# Program Title : Lab Activity 1 - Array Operations
# Purpose       : This program applies basic array operations
#                 such as insert, delete, search, traverse,
#                 make_null, is_empty, and is_full.
# Date Written  : July 1, 2026
# Language      : Python 3
# Written by    : Your Name
# ============================================================


# ------------------------------------------------------------
# Maximum size of the array
# ------------------------------------------------------------
MAX = 5

# ------------------------------------------------------------
# Fixed-size array
# None means the position has no active value
# ------------------------------------------------------------
arr = [None] * MAX

# ------------------------------------------------------------
# n represents the current number of active elements
# ------------------------------------------------------------
n = 0


# ------------------------------------------------------------
# Function: make_null
# Purpose : Clears the array by setting n to 0
# ------------------------------------------------------------
def make_null():
    global n

    for i in range(MAX):
        arr[i] = None

    n = 0
    print("Array has been cleared.")


# ------------------------------------------------------------
# Function: is_empty
# Purpose : Checks if the array has no active elements
# ------------------------------------------------------------
def is_empty():
    return n == 0


# ------------------------------------------------------------
# Function: is_full
# Purpose : Checks if the array has reached maximum size
# ------------------------------------------------------------
def is_full():
    return n == MAX


# ------------------------------------------------------------
# Function: insert
# Purpose : Inserts a value at a specific position
# ------------------------------------------------------------
def insert(value, position):
    global n

    if is_full():
        print("Array is full. Cannot insert value.")
        return

    if position < 0 or position > n:
        print("Invalid position.")
        return

    # Shift elements to the right to make space
    for i in range(n - 1, position - 1, -1):
        arr[i + 1] = arr[i]

    arr[position] = value
    n += 1

    print(value, "inserted at position", position)
    traverse()


# ------------------------------------------------------------
# Function: delete
# Purpose : Deletes an element from a specific position
# ------------------------------------------------------------
def delete(position):
    global n

    if is_empty():
        print("Array is empty. Cannot delete value.")
        return

    if position < 0 or position >= n:
        print("Invalid position.")
        return

    deleted_value = arr[position]

    # Shift elements to the left to close the gap
    for i in range(position, n - 1):
        arr[i] = arr[i + 1]

    arr[n - 1] = None
    n -= 1

    print(deleted_value, "deleted from position", position)
    traverse()


# ------------------------------------------------------------
# Function: search
# Purpose : Searches for a value and returns its index
# ------------------------------------------------------------
def search(value):
    for i in range(n):
        if arr[i] == value:
            return i

    return -1


# ------------------------------------------------------------
# Function: traverse
# Purpose : Displays all active elements in the array
# ------------------------------------------------------------
def traverse():
    if is_empty():
        print("Array is empty.")
        return

    print("Current Array:")

    for i in range(n):
        print(arr[i])


# ------------------------------------------------------------
# Function: display_menu
# Purpose : Displays the array operations menu
# ------------------------------------------------------------
def display_menu():
    print("\n========== ARRAY OPERATIONS MENU ==========")
    print("1. Insert")
    print("2. Delete")
    print("3. Search")
    print("4. Traverse")
    print("5. Check if Empty")
    print("6. Check if Full")
    print("7. Make Null")
    print("8. Exit")


# ------------------------------------------------------------
# Main Program
# ------------------------------------------------------------
while True:
    display_menu()

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        try:
            value = int(input("Enter value to insert: "))
            position = int(input("Enter position: "))
            insert(value, position)
        except ValueError:
            print("Invalid input. Please enter numeric values.")

    elif choice == "2":
        try:
            position = int(input("Enter position to delete: "))
            delete(position)
        except ValueError:
            print("Invalid input. Please enter a numeric position.")

    elif choice == "3":
        try:
            value = int(input("Enter value to search: "))
            index = search(value)

            if index != -1:
                print(value, "is found at index", index)
            else:
                print(value, "is not found in the array.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

    elif choice == "4":
        traverse()

    elif choice == "5":
        if is_empty():
            print("Array is empty.")
        else:
            print("Array is not empty.")

    elif choice == "6":
        if is_full():
            print("Array is full.")
        else:
            print("Array is not full.")

    elif choice == "7":
        make_null()

    elif choice == "8":
        print("Program ended. Thank you!")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 8.")
