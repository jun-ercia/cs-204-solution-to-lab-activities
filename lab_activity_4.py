# ============================================================
# Program Title : Customer Service Queue Management System
# Purpose       : This program simulates a customer service
#                 queue using Queue ADT implemented with
#                 a linked list.
# Date Written  : July 2026
# Language      : Python 3
# Written by    : Your Name
# ============================================================


# ------------------------------------------------------------
# Class: Node
# Purpose: Represents one element in the linked list queue.
# ------------------------------------------------------------
class Node:

    def __init__(self, data):
        # Store the complete customer record
        self.data = data

        # Reference to the next node
        self.next = None


# ------------------------------------------------------------
# Class: LinkedQueue
# Purpose: Implements Queue ADT using a linked list.
# ------------------------------------------------------------
class LinkedQueue:

    def __init__(self):
        # FRONT points to the first node
        self.FRONT = None

        # REAR points to the last node
        self.REAR = None

    # --------------------------------------------------------
    # Method: is_empty
    # Purpose: Checks whether the queue has no nodes.
    # --------------------------------------------------------
    def is_empty(self):
        return self.FRONT is None

    # --------------------------------------------------------
    # Method: enqueue
    # Purpose: Adds a new customer at the rear of the queue.
    # --------------------------------------------------------
    def enqueue(self, customer_record):

        # Create a new node containing the customer record
        new_node = Node(customer_record)

        # If the queue is empty, both FRONT and REAR
        # point to the new node
        if self.is_empty():
            self.FRONT = new_node
            self.REAR = new_node

        else:
            # Connect the current rear node to the new node
            self.REAR.next = new_node

            # Move REAR to the new node
            self.REAR = new_node

    # --------------------------------------------------------
    # Method: dequeue
    # Purpose: Removes and returns the front customer.
    # --------------------------------------------------------
    def dequeue(self):

        # Check for queue underflow
        if self.is_empty():
            return None

        # Save the front node temporarily
        temp = self.FRONT

        # Get the customer record
        customer_record = temp.data

        # Move FRONT to the next node
        self.FRONT = self.FRONT.next

        # If the queue becomes empty, reset REAR
        if self.FRONT is None:
            self.REAR = None

        # Disconnect the removed node
        temp.next = None

        return customer_record

    # --------------------------------------------------------
    # Method: peek
    # Purpose: Returns the front customer without removing it.
    # --------------------------------------------------------
    def peek(self):

        if self.is_empty():
            return None

        return self.FRONT.data

    # --------------------------------------------------------
    # Method: size
    # Purpose: Counts and returns the number of customers.
    # --------------------------------------------------------
    def size(self):

        count = 0
        current = self.FRONT

        # Traverse the linked list
        while current is not None:
            count += 1
            current = current.next

        return count

    # --------------------------------------------------------
    # Method: search
    # Purpose: Searches for a customer number in the queue.
    # --------------------------------------------------------
    def search(self, customer_number):

        current = self.FRONT

        while current is not None:
            if current.data["customer_number"].lower() == customer_number.lower():
                return current.data

            current = current.next

        return None

    # --------------------------------------------------------
    # Method: display
    # Purpose: Displays customers from FRONT to REAR.
    # --------------------------------------------------------
    def display(self):

        if self.is_empty():
            print("\nNo customers in the queue.")
            return

        print("\nCustomer Queue:")
        print("-" * 40)

        current = self.FRONT
        position = 1

        while current is not None:
            customer = current.data

            print("Queue Position:", position)
            print("Customer Number:", customer["customer_number"])
            print("Customer Name:", customer["customer_name"])
            print("Service Needed:", customer["service_needed"])
            print("-" * 40)

            position += 1
            current = current.next

    # --------------------------------------------------------
    # Method: display_structure
    # Purpose: Displays the linked-list queue structure.
    # --------------------------------------------------------
    def display_structure(self):

        if self.is_empty():
            print("\nFRONT = None")
            print("REAR  = None")
            print("Queue is empty.")
            return

        print("\nLinked List Queue Structure:")
        print("FRONT")

        current = self.FRONT

        while current is not None:
            customer_number = current.data["customer_number"]

            print("  ↓")
            print("[", customer_number, " | NEXT ]", sep="")

            current = current.next

        print("  ↓")
        print("NULL")
        print("REAR points to:", self.REAR.data["customer_number"])

    # --------------------------------------------------------
    # Method: clear
    # Purpose: Removes all customers from the queue.
    # --------------------------------------------------------
    def clear(self):

        current = self.FRONT

        # Disconnect every node
        while current is not None:
            next_node = current.next
            current.next = None
            current = next_node

        self.FRONT = None
        self.REAR = None


# ------------------------------------------------------------
# Function: display_customer
# Purpose: Displays one complete customer record.
# ------------------------------------------------------------
def display_customer(customer):

    print("Customer Number:", customer["customer_number"])
    print("Customer Name:", customer["customer_name"])
    print("Service Needed:", customer["service_needed"])


# ------------------------------------------------------------
# Function: get_non_blank_input
# Purpose: Prevents the user from entering blank input.
# ------------------------------------------------------------
def get_non_blank_input(prompt):

    while True:
        value = input(prompt).strip()

        if value == "":
            print("Input cannot be blank.")
        else:
            return value


# ------------------------------------------------------------
# Function: display_menu
# Purpose: Displays the program menu.
# ------------------------------------------------------------
def display_menu():

    print("\n========================================")
    print("CUSTOMER SERVICE QUEUE SYSTEM")
    print("Queue ADT Using Linked List")
    print("========================================")
    print("[1] Add Customer to Queue")
    print("[2] Serve Customer")
    print("[3] View Next Customer")
    print("[4] Display All Customers")
    print("[5] Check if Queue is Empty")
    print("[6] Display Number of Customers")
    print("[7] Clear Customer Queue")
    print("[8] Display Queue Structure")
    print("[9] Exit")
    print("========================================")


# ------------------------------------------------------------
# Main Program
# ------------------------------------------------------------

customer_queue = LinkedQueue()

while True:

    display_menu()

    choice = input("Enter your choice: ").strip()

    # --------------------------------------------------------
    # Option 1: Add Customer to Queue
    # --------------------------------------------------------
    if choice == "1":

        print("\nADD CUSTOMER")

        customer_number = get_non_blank_input(
            "Enter Customer Number: "
        ).upper()

        # Check for duplicate customer number
        existing_customer = customer_queue.search(customer_number)

        if existing_customer is not None:
            print("Customer number already exists.")

        else:
            customer_name = get_non_blank_input(
                "Enter Customer Name: "
            )

            service_needed = get_non_blank_input(
                "Enter Service Needed: "
            )

            # Store all customer information in a dictionary
            customer_record = {
                "customer_number": customer_number,
                "customer_name": customer_name,
                "service_needed": service_needed
            }

            customer_queue.enqueue(customer_record)

            print("Customer added to the queue successfully.")

    # --------------------------------------------------------
    # Option 2: Serve Customer
    # --------------------------------------------------------
    elif choice == "2":

        served_customer = customer_queue.dequeue()

        if served_customer is None:
            print("\nNo customers in the queue.")

        else:
            print("\nNow serving:")
            display_customer(served_customer)

    # --------------------------------------------------------
    # Option 3: View Next Customer
    # --------------------------------------------------------
    elif choice == "3":

        next_customer = customer_queue.peek()

        if next_customer is None:
            print("\nNo next customer available.")

        else:
            print("\nNext Customer:")
            display_customer(next_customer)

    # --------------------------------------------------------
    # Option 4: Display All Customers
    # --------------------------------------------------------
    elif choice == "4":

        customer_queue.display()

    # --------------------------------------------------------
    # Option 5: Check if Queue is Empty
    # --------------------------------------------------------
    elif choice == "5":

        if customer_queue.is_empty():
            print("\nThe customer queue is empty.")
        else:
            print("\nThe customer queue is not empty.")

    # --------------------------------------------------------
    # Option 6: Display Number of Customers
    # --------------------------------------------------------
    elif choice == "6":

        print(
            "\nNumber of customers in queue:",
            customer_queue.size()
        )

    # --------------------------------------------------------
    # Option 7: Clear Customer Queue
    # --------------------------------------------------------
    elif choice == "7":

        if customer_queue.is_empty():
            print("\nThe customer queue is already empty.")

        else:
            customer_queue.clear()
            print("\nAll customers have been cleared from the queue.")

    # --------------------------------------------------------
    # Option 8: Display Queue Structure
    # --------------------------------------------------------
    elif choice == "8":

        customer_queue.display_structure()

    # --------------------------------------------------------
    # Option 9: Exit Program
    # --------------------------------------------------------
    elif choice == "9":

        print("\nProgram ended. Thank you!")
        break

    # --------------------------------------------------------
    # Invalid Menu Choice
    # --------------------------------------------------------
    else:
        print("\nInvalid menu choice. Please enter a number from 1 to 9.")
