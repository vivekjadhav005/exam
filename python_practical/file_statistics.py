#Write a Python program that reads a filename from the user and displays the number of lines, words and characters in the file. Handle FileNotFoundError and PermissionError. Also create a user-defined exception EmptyFileError that is raised when the file is empty.

class EmptyFileError(Exception):
    pass


try:
    filename = input("Enter filename: ")

    with open(filename, "r") as file:
        content = file.read()

    if len(content) == 0:
        raise EmptyFileError("The file is empty!")

    lines = len(content.splitlines())
    words = len(content.split())
    characters = len(content)

    print("\n--- File Statistics ---")
    print("Number of Lines:", lines)
    print("Number of Words:", words)
    print("Number of Characters:", characters)

except FileNotFoundError:
    print("Error: File not found!")

except PermissionError:
    print("Error: Permission denied!")

except EmptyFileError as e:
    print("Error:", e)


    