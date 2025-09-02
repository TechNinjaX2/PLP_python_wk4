filename = input("Enter the name of the file you want to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()

    modified_content = content + "\n meme\n"

    new_filename = "new_" + filename
    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)
        print(f"Modified version written to {new_filename}")

except FileNotFoundError:
    print("File doesn't exist")
except PermissionError:
    print("Can't read file")
except Exception as error:
    print(f"Something went wrong: {error}")

