#Write a Python program that implements a menu-driven list manager with the following options: append an element, insert at a given position, remove an element by value, reverse the list, find the index and frequency of an element, and display the list. Use a loop so the menu repeats until the user selects Exit.


my_list = []

while True:
    print("\n--- List Manager ---")
    print("1. Append an element")
    print("2. Insert at a position")
    print("3. Remove an element")
    print("4. Reverse the list")
    print("5. Find index and frequency")
    print("6. Display the list")
    print("7. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            element = int(input("Enter element: "))
            my_list.append(element)
            print("Element appended successfully!")

        elif choice == 2:
            element = int(input("Enter element: "))
            position = int(input("Enter position: "))
            my_list.insert(position, element)
            print("Element inserted successfully!")

        elif choice == 3:
            element = int(input("Enter element to remove: "))
            if element in my_list:
                my_list.remove(element)
                print("Element removed successfully!")
            else:
                print("Element not found!")

        elif choice == 4:
            my_list.reverse()
            print("List reversed successfully!")

        elif choice == 5:
            element = int(input("Enter element to search: "))
            if element in my_list:
                print("Index:", my_list.index(element))
                print("Frequency:", my_list.count(element))
            else:
                print("Element not found!")

        elif choice == 6:
            print("List:", my_list)

        elif choice == 7:
            print("Exiting List Manager!")
            break

        else:
            print("Invalid choice! Please try again.")

    except ValueError:
        print("Please enter a valid number.")

        