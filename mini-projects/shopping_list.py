# ask user products for list of products until stop
items = []

while True:
    # MENU
    print("""
__________
1. ADD
2. SHOW
3. DELETE
4. EXIT
__________""")

    command = input("\nEnter the command: ")
    
    # match-case
    match command:
        case '1':
            item = input("Enter the item: ")
            items.append(item)
        case '2':
            # print all products with numbers and print total number
            for index, item in enumerate(items, start = 1):
                print(index, item)
        case '3':
            index = int(input("Which number to remove: "))
            if index >= 1 and index <= len(items): 
                items.pop(index-1)
                print(f"{item} deleted from the list")
            else:
                print(f"{item} is not in the list")
        case '4':
            break
        case _ :
            print("Invalid command. Try again!")
    
# total
print(f"Total number of products: {len(items)}")