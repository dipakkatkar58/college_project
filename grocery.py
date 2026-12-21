from collections import deque

# 1. HASH MAP
products = {}

# 2. SET
product_codes = set()

# 3. QUEUE
orders = deque()

# 4. STACK
browsing_history = []

# 5. LINKED LIST
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add_product(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head

            while current.next is not None:
                current = current.next

            current.next = new_node

    def display(self):
        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


product_list = LinkedList()


# 6. TREE
class TreeNode:
    def __init__(self, name):
        self.name = name
        self.children = []

    def add_child(self, child):
        self.children.append(child)

    def display(self, level=0):
        print("  " * level + self.name)

        for child in self.children:
            child.display(level + 1)


# Creating category tree
root = TreeNode("Grocery")

drinks = TreeNode("Drinks")
food = TreeNode("Food")
household = TreeNode("Household")

root.add_child(drinks)
root.add_child(food)
root.add_child(household)

drinks.add_child(TreeNode("Milk"))
drinks.add_child(TreeNode("Juice"))

food.add_child(TreeNode("Rice"))
food.add_child(TreeNode("Sugar"))

household.add_child(TreeNode("Soap"))


# ADD PRODUCT
def add_product():
    code = input("Enter product code: ")
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))

    if code in product_codes:
        print("Duplicate product code not allowed!")
        return

    products[code] = {
        "name": name,
        "quantity": quantity
    }

    product_codes.add(code)
    product_list.add_product(name)

    print("Product added successfully!")


# SEARCH PRODUCT
def search_product():
    code = input("Enter product code to search: ")

    if code in products:
        print("Product found!")
        print("Code:", code)
        print("Name:", products[code]["name"])
        print("Quantity:", products[code]["quantity"])

        browsing_history.append(code)

    else:
        print("Product not found!")


# ADD CUSTOMER ORDER
def add_order():
    order_id = input("Enter order ID: ")
    product_code = input("Enter product code: ")

    if product_code not in products:
        print("Product does not exist!")
        return

    quantity = int(input("Enter order quantity: "))

    if quantity <= 0:
        print("Invalid quantity!")
        return

    if quantity > products[product_code]["quantity"]:
        print("Insufficient stock!")
        return

    order = {
        "order_id": order_id,
        "product_code": product_code,
        "quantity": quantity
    }

    orders.append(order)

    print("Order added successfully!")


# PROCESS CUSTOMER ORDER
def process_order():
    if len(orders) == 0:
        print("No pending orders!")
        return

    order = orders.popleft()

    code = order["product_code"]
    quantity = order["quantity"]

    products[code]["quantity"] -= quantity

    print("Order processed successfully!")
    print("Order ID:", order["order_id"])
    print("Remaining stock:", products[code]["quantity"])


# GO BACK TO PREVIOUS PRODUCT
def go_back():
    if len(browsing_history) > 1:
        browsing_history.pop()

        previous_code = browsing_history[-1]

        print("Previous product:")
        print(products[previous_code]["name"])

    else:
        print("No previous browsing history!")


# DISPLAY LINKED LIST
def show_products():
    print("Product sequence:")
    product_list.display()


# DISPLAY CATEGORY TREE
def show_categories():
    print("Grocery Category Tree:")
    root.display()


# DISPLAY ALL PRODUCTS
def display_products():
    if not products:
        print("No products available!")
        return

    for code, details in products.items():
        print(
            "Code:", code,
            "| Name:", details["name"],
            "| Quantity:", details["quantity"]
        )


# MAIN MENU
while True:

    print("\n===== GROCERY SHOP SYSTEM =====")
    print("1. Add Product")
    print("2. Search Product")
    print("3. Add Customer Order")
    print("4. Process Order")
    print("5. Go Back to Previous Product")
    print("6. Show Linked List")
    print("7. Show Category Tree")
    print("8. Display All Products")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        search_product()

    elif choice == "3":
        add_order()

    elif choice == "4":
        process_order()

    elif choice == "5":
        go_back()

    elif choice == "6":
        show_products()

    elif choice == "7":
        show_categories()

    elif choice == "8":
        display_products()

    elif choice == "9":
        print("Thank you for using Grocery Shop System!")
        break

    else:
        print("Invalid choice! Try again.")