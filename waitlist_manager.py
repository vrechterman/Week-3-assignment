# Create a Node class to represent each customer in the waitlist
class Node:
    '''
    A class representing a node in a linked list.
    Attributes:
        name (str): The name of the customer.
        next (Node): A reference to the next node in the list.
    '''
    def __init__(self, name):
        self.name = name
        self.next = None


# Create a LinkedList class to manage the waitlist
class LinkedList:
    '''
    A class representing a linked list to manage a waitlist.
    Attributes:
        head (Node): The first node in the linked list.
    Methods:
        add_front(name): Adds a customer to the front of the waitlist.
        add_end(name): Adds a customer to the end of the waitlist.
        remove(name): Removes a customer from the waitlist by name.
        print_list(): Prints the current waitlist.
    '''
    def __init__(self):
        self.head = None

    def add_front(self, name):
        new_node = Node(name)
        new_node.next = self.head
        self.head = new_node
        print(f"{name} added to the front of the waitlist.")

    def add_end(self, name):
        new_node = Node(name)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        print(f"{name} added to the end of the waitlist.")

    def remove(self, name):
        current = self.head
        prev = None
        while current:
            if current.name == name:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                print(f"Removed {name} from the waitlist.")
                return
            prev = current
            current = current.next
        print(f"{name} not found.")

    def print_list(self):
        if not self.head:
            print("The waitlist is empty.")
            return
        current = self.head
        while current:
            print(f"- {current.name}")
            current = current.next


def waitlist_generator():
    # Create a new linked list instance
    waitlist = LinkedList()
    
    while True:
        print("\n--- Waitlist Manager ---")
        print("1. Add customer to front")
        print("2. Add customer to end")
        print("3. Remove customer by name")
        print("4. Print waitlist")
        print("5. Exit")
        
        choice = input("Choose an option (1–5): ")
        
        if choice == "1":
            name = input("Enter customer name to add to front: ")
            waitlist.add_front(name)

        elif choice == "2":
            name = input("Enter customer name to add to end: ")
            waitlist.add_end(name)

        elif choice == "3":
            name = input("Enter customer name to remove: ")
            waitlist.remove(name)

        elif choice == "4":
            print("Current waitlist:")
            waitlist.print_list()

        elif choice == "5":
            print("Exiting waitlist manager.")
            break
        else:
            print("Invalid option. Please choose 1–5.")


# Call the waitlist_generator function to start the program
if __name__ == "__main__":
    waitlist_generator()


'''
My list for the assignment waitlist manager week 3, is it uses a
 list data structure, by using node to be able to manage the costumers’ 
 names. A node is where it can be allocated memory independent without 
 needing to allocate all the space at once. And a linked list stores each 
 value in a separate node, and nodes don’t need to be next to each other 
 in memory. With this being said it can be added to a new spot in memory
  without even being to be located between the two items in the list. 
  So, all together the linked list is able to manage the nodes starting 
  with the head. Which this means it will point to the first costumer. 
Mentioning the head, it actually plays a very important role, it the 
entry point to the whole waitlist that we are doing for this code/assignment, 
without the head none of it would work. Once a customer is added to the front
 of the linked list, the new node would become the head. 
A real engineer might need a custom list like this for operating system. 
Operating systems use linked lists as well, rather than an aray. 
This is because it uses it to manage the processes and memory, making it quicker 
and more efficient. Another example would be data bases and game engines, 
they can also use linked lists to be able to track the objects memory. 

'''

