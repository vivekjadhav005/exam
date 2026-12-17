#Write a Python program that accepts a file name from the user, opens the file and displays its content. Handle FileNotFoundError and PermissionError, and make sure the file is closed using the finally block.


# Read file using try, except and finally

try:
    filename = input("Enter file name: ")

    file = open(filename, "r")

    content = file.read()
    print("\nFile Content:")
    print(content)

except FileNotFoundError:
    print("Error: File not found")

except PermissionError:
    print("Error: Permission denied")

finally:
    try:
        file.close()
        print("File closed successfully")
    except NameError:
        pass


    