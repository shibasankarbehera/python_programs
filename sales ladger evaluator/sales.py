def add_sale():
    product = input("Enter Product Name: ")
    amount = input("Enter Sale Amount: ")

    file = open("sales.txt", "a")
    file.write(product + "," + amount + "\n")
    file.close()

    print("Record Saved.")


def view_sales():
    try:
        file = open("sales.txt", "r")
        data = file.readlines()
        file.close()

        print("\nSales Records:")
        for line in data:
            product, amount = line.strip().split(",")
            print("Product:", product, " Amount:", amount)

    except FileNotFoundError:
        print("No sales records found.")


def total_sales():
    total = 0
    try:
        file = open("sales.txt", "r")
        for line in file:
            product, amount = line.strip().split(",")
            total += int(amount)
        file.close()

        print("Total Revenue Today:", total)

    except FileNotFoundError:
        print("No sales records found.")


while True:
    print("\n1. Add Product Sale")
    print("2. View All Sales Records")
    print("3. Calculate Total Sales Amount")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_sale()
    elif choice == "2":
        view_sales()
    elif choice == "3":
        total_sales()
    elif choice == "4":
        print("Program Closed.")
        break
    else:
        print("Invalid Choice")