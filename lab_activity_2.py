# ============================================================
# Program Title : Shopping Cart Management System Using Singly Linked List
# Purpose       : This program manages shopping cart items using
#                 a singly linked list. It allows the user to add,
#                 delete, search, display, compute total, clear,
#                 and check cart items.
# Date Written  : July 2026
# Language      : Python 3
# Written by    : Your Name
# ============================================================


# ------------------------------------------------------------
# Class: Node
# Purpose: Represents one node in the linked list.
# Each node stores one cart item record.
# ------------------------------------------------------------
class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


# ------------------------------------------------------------
# Class: SinglyLinkedList
# Purpose: Represents the shopping cart using a singly linked list.
# ------------------------------------------------------------
class SinglyLinkedList:

    def __init__(self):
        self.head = None

    # --------------------------------------------------------
    # Method: make_null
    # Purpose: Clears all cart items.
    # --------------------------------------------------------
    def make_null(self):
        self.head = None

    # --------------------------------------------------------
    # Method: is_empty
    # Purpose: Checks if the cart has no items.
    # --------------------------------------------------------
    def is_empty(self):
        return self.head is None

    # --------------------------------------------------------
    # Method: insert_at_end
    # Purpose: Adds a new item record at the end of the cart.
    # --------------------------------------------------------
    def insert_at_end(self, item_record):
        new_node = Node(item_record)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new_node

    # --------------------------------------------------------
    # Method: delete_by_value
    # Purpose: Deletes an item using Item Code.
    # --------------------------------------------------------
    def delete_by_value(self, item_code):
        if self.head is None:
            return False

        if self.head.data["item_code"] == item_code:
            self.head = self.head.next
            return True

        prev = self.head
        curr = self.head.next

        while curr is not None and curr.data["item_code"] != item_code:
            prev = curr
            curr = curr.next

        if curr is None:
            return False

        prev.next = curr.next
        return True

    # --------------------------------------------------------
    # Method: search
    # Purpose: Searches for an item using Item Code.
    # --------------------------------------------------------
    def search(self, item_code):
        temp = self.head

        while temp is not None:
            if temp.data["item_code"] == item_code:
                return temp.data

            temp = temp.next

        return None

    # --------------------------------------------------------
    # Method: traverse
    # Purpose: Displays all cart items.
    # --------------------------------------------------------
    def traverse(self):
        if self.head is None:
            print("No items in the cart.")
            return

        temp = self.head

        print("\nShopping Cart Items:\n")

        while temp is not None:
            item = temp.data

            print("Item Code:", item["item_code"])
            print("Item Name:", item["item_name"])
            print("Quantity:", item["quantity"])
            print("Price: {:.2f}".format(item["price"]))
            print("Subtotal: {:.2f}".format(item["subtotal"]))
            print()

            temp = temp.next

    # --------------------------------------------------------
    # Method: compute_total
    # Purpose: Computes the total amount of all cart items.
    # --------------------------------------------------------
    def compute_total(self):
        total = 0
        temp = self.head

        while temp is not None:
            total += temp.data["subtotal"]
            temp = temp.next

        return total


# ------------------------------------------------------------
# Function: get_non_blank_input
# Purpose : Prevents blank input.
# ------------------------------------------------------------
def get_non_blank_input(prompt):
    while True:
        value = input(prompt).strip()

        if value != "":
            return value

        print("Input cannot be blank. Please try again.")


# ------------------------------------------------------------
# Function: get_positive_integer
# Purpose : Gets a quantity greater than zero.
# ------------------------------------------------------------
def get_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))

            if value > 0:
                return value

            print("Quantity must be greater than 0.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")


# ------------------------------------------------------------
# Function: get_positive_float
# Purpose : Gets a price greater than zero.
# ------------------------------------------------------------
def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))

            if value > 0:
                return value

            print("Price must be greater than 0.")

        except ValueError:
            print("Invalid input. Please enter a valid amount.")


# ------------------------------------------------------------
# Function: display_item
# Purpose : Displays one item record.
# ------------------------------------------------------------
def display_item(item):
    print("\nItem Found:")
    print("Item Code:", item["item_code"])
    print("Item Name:", item["item_name"])
    print("Quantity:", item["quantity"])
    print("Price: {:.2f}".format(item["price"]))
    print("Subtotal: {:.2f}".format(item["subtotal"]))


# ------------------------------------------------------------
# Function: display_menu
# Purpose : Displays the main menu.
# ------------------------------------------------------------
def display_menu():
    print("\n========================================")
    print("SHOPPING CART MANAGEMENT SYSTEM")
    print("Using Singly Linked List")
    print("========================================")
    print("[1] Add Item to Cart")
    print("[2] Delete Item from Cart")
    print("[3] Search Item")
    print("[4] Display All Cart Items")
    print("[5] Compute Total Amount")
    print("[6] Check if Cart is Empty")
    print("[7] Clear All Cart Items")
    print("[8] Exit")
    print("========================================")


# ------------------------------------------------------------
# Main Program
# ------------------------------------------------------------
cart = SinglyLinkedList()

while True:
    display_menu()

    choice = input("Enter your choice: ").strip()

    # --------------------------------------------------------
    # Option 1: Add Item to Cart
    # --------------------------------------------------------
    if choice == "1":
        item_code = get_non_blank_input("Enter Item Code: ")

        if cart.search(item_code) is not None:
            print("Item Code already exists.")
        else:
            item_name = get_non_blank_input("Enter Item Name: ")
            quantity = get_positive_integer("Enter Quantity: ")
            price = get_positive_float("Enter Price: ")

            subtotal = quantity * price

            item_record = {
                "item_code": item_code,
                "item_name": item_name,
                "quantity": quantity,
                "price": price,
                "subtotal": subtotal
            }

            cart.insert_at_end(item_record)

            print("Item added to cart successfully.")

    # --------------------------------------------------------
    # Option 2: Delete Item from Cart
    # --------------------------------------------------------
    elif choice == "2":
        item_code = get_non_blank_input("Enter Item Code to delete: ")

        if cart.delete_by_value(item_code):
            print("Item deleted successfully.")
        else:
            print("Item not found.")

    # --------------------------------------------------------
    # Option 3: Search Item
    # --------------------------------------------------------
    elif choice == "3":
        item_code = get_non_blank_input("Enter Item Code to search: ")

        item = cart.search(item_code)

        if item is not None:
            display_item(item)
        else:
            print("Item not found.")

    # --------------------------------------------------------
    # Option 4: Display All Cart Items
    # --------------------------------------------------------
    elif choice == "4":
        cart.traverse()

    # --------------------------------------------------------
    # Option 5: Compute Total Amount
    # --------------------------------------------------------
    elif choice == "5":
        if cart.is_empty():
            print("No items in the cart.")
        else:
            total = cart.compute_total()
            print("Total Amount: {:.2f}".format(total))

    # --------------------------------------------------------
    # Option 6: Check if Cart is Empty
    # --------------------------------------------------------
    elif choice == "6":
        if cart.is_empty():
            print("The cart is empty.")
        else:
            print("The cart is not empty.")

    # --------------------------------------------------------
    # Option 7: Clear All Cart Items
    # --------------------------------------------------------
    elif choice == "7":
        cart.make_null()
        print("All cart items have been cleared.")

    # --------------------------------------------------------
    # Option 8: Exit Program
    # --------------------------------------------------------
    elif choice == "8":
        print("Program ended. Thank you!")
        break

    # --------------------------------------------------------
    # Invalid Menu Choice
    # --------------------------------------------------------
    else:
        print("Invalid choice. Please enter a number from 1 to 8.")
