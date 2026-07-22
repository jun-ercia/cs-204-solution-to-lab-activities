# ============================================================
# Program Title : Document Editing History System Using Stack ADT
# Purpose       : This program simulates a document editing
#                 history system using Stack ADT implemented
#                 with an array.
# Date Written  : July 2026
# Language      : Python 3
# Written by    : Your Name
# ============================================================


# ------------------------------------------------------------
# Class: ArrayStack
# Purpose: Represents a stack using an array/list.
# ------------------------------------------------------------
class ArrayStack:

    def __init__(self, max_size):
        # Maximum number of elements allowed in the stack
        self.MAX = max_size

        # Create an empty array with a fixed size
        self.stack = [None] * self.MAX

        # TOP is -1 when the stack is empty
        self.TOP = -1

    # --------------------------------------------------------
    # Method: is_empty
    # Purpose: Checks if the stack has no elements.
    # --------------------------------------------------------
    def is_empty(self):
        return self.TOP == -1

    # --------------------------------------------------------
    # Method: is_full
    # Purpose: Checks if the stack is already full.
    # --------------------------------------------------------
    def is_full(self):
        return self.TOP == self.MAX - 1

    # --------------------------------------------------------
    # Method: push
    # Purpose: Adds a new editing action to the stack.
    # --------------------------------------------------------
    def push(self, value):
        if self.is_full():
            return False

        self.TOP += 1
        self.stack[self.TOP] = value

        return True

    # --------------------------------------------------------
    # Method: pop
    # Purpose: Removes and returns the most recent action.
    # --------------------------------------------------------
    def pop(self):
        if self.is_empty():
            return None

        item = self.stack[self.TOP]

        # Clear the removed array position
        self.stack[self.TOP] = None

        self.TOP -= 1

        return item

    # --------------------------------------------------------
    # Method: peek
    # Purpose: Returns the top action without removing it.
    # --------------------------------------------------------
    def peek(self):
        if self.is_empty():
            return None

        return self.stack[self.TOP]

    # --------------------------------------------------------
    # Method: size
    # Purpose: Returns the number of editing actions.
    # --------------------------------------------------------
    def size(self):
        return self.TOP + 1

    # --------------------------------------------------------
    # Method: display
    # Purpose: Displays actions from most recent to oldest.
    # --------------------------------------------------------
    def display(self):
        if self.is_empty():
            print("No editing history available.")
            return

        print("\nEditing History:")

        for i in range(self.TOP, -1, -1):
            print(self.stack[i])

    # --------------------------------------------------------
    # Method: clear
    # Purpose: Removes all editing actions from the stack.
    # --------------------------------------------------------
    def clear(self):
        for i in range(self.TOP + 1):
            self.stack[i] = None

        self.TOP = -1


# ------------------------------------------------------------
# Function: display_menu
# Purpose: Displays the available program options.
# ------------------------------------------------------------
def display_menu():
    print("\n========================================")
    print("DOCUMENT EDITING HISTORY SYSTEM")
    print("Stack ADT Using Array")
    print("========================================")
    print("[1] Add Editing Action")
    print("[2] Undo Last Action")
    print("[3] View Last Editing Action")
    print("[4] Display All Editing Actions")
    print("[5] Check if Editing History is Empty")
    print("[6] Check if Editing History is Full")
    print("[7] Display Number of Editing Actions")
    print("[8] Clear Editing History")
    print("[9] Exit")
    print("========================================")


# ------------------------------------------------------------
# Main Program
# ------------------------------------------------------------

# Create an editing history stack with a maximum size of 5
editing_history = ArrayStack(5)

while True:
    display_menu()

    choice = input("Enter your choice: ").strip()

    # Add Editing Action
    if choice == "1":
        if editing_history.is_full():
            print("\nEditing history is full. Cannot add more actions.")
        else:
            action = input("Enter editing action: ").strip()

            # Prevent blank editing actions
            while action == "":
                print("Editing action cannot be blank.")
                action = input("Enter editing action: ").strip()

            if editing_history.push(action):
                print("Editing action added successfully.")

    # Undo Last Action
    elif choice == "2":
        removed_action = editing_history.pop()

        if removed_action is None:
            print("\nNo editing action available to undo.")
        else:
            print("\nUndo completed.")
            print("Removed action:", removed_action)

    # View Last Editing Action
    elif choice == "3":
        last_action = editing_history.peek()

        if last_action is None:
            print("\nNo last editing action available.")
        else:
            print("\nLast editing action:", last_action)

    # Display All Editing Actions
    elif choice == "4":
        editing_history.display()

    # Check if Editing History is Empty
    elif choice == "5":
        if editing_history.is_empty():
            print("\nThe editing history is empty.")
        else:
            print("\nThe editing history is not empty.")

    # Check if Editing History is Full
    elif choice == "6":
        if editing_history.is_full():
            print("\nThe editing history is full.")
        else:
            print("\nThe editing history is not full.")

    # Display Number of Editing Actions
    elif choice == "7":
        print(
            "\nNumber of editing actions:",
            editing_history.size()
        )

    # Clear Editing History
    elif choice == "8":
        editing_history.clear()
        print("\nEditing history has been cleared.")

    # Exit Program
    elif choice == "9":
        print("\nProgram ended. Thank you!")
        break

    # Invalid Menu Choice
    else:
        print("\nInvalid menu choice. Please enter a number from 1 to 9.")
