def main():
    # Ask the user for the filename
    filename = input("Enter the filename to read: ")

    # Open and read the file
    with open(filename, "r") as file:
        content = file.read()

    # Modify the content (example: make everything uppercase)
    modified_content = content.upper()

    # Write to a new file
    new_filename = "modified_" + filename
    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)

    print(f"✅ File modified successfully! Saved as '{new_filename}'")


if __name__ == "__main__":
    main()
