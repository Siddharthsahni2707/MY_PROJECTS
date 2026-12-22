file_name = input("Enter the file name (with extension): ").strip()

def read_file():
    try:
        with open(file_name, "r") as file:
            content = file.read()
            print("File content:\n", content)
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found.")

def write_file():
    try:
        with open(file_name, "w") as file:
            content = input("Enter the content to write to the file: ")
            file.write(content)
            print("Content written to the file successfully.")
    except IOError:
        print(f"Error: Could not write to the file '{file_name}'.")

def append_file():
    try:
        with open(file_name, "a") as file:
            content = input("enter the content you want to append to this file:")
            file.write(content + "\n")
            print("Content appended to the file successfully.")
    except IOError:
        print(f"Error: Could not append to the file '{file_name}'.")

def delete_file():
    try:
        import os
        os.remove(file_name)
        print(f"File '{file_name}' deleted successfully.")
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found.")

while True:
    perform = input("Choose an action: read, write, append, delete, or exit: ").strip().lower()
    try:
        if perform == "read":
            read_file()
        elif perform == "write":
            write_file()
        elif perform == "append":
            append_file()
        elif perform == "delete":
            delete_file()
        elif perform == "exit":
            print("Exiting the program.")
            break
        else:
            print("Invalid action. Please enter read, write, append, delete, or exit.")
    except Exception as e:
        print(f"An error occurred: {e}")
