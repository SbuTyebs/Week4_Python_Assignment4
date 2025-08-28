import os

# Define a function to read and display the content of a user-specified file
def read_user_file():
    filename = input("Enter the filename you want to read: ")

    # Check if the specified file exists in the directory
    if os.path.exists(filename):
        file = open(filename, 'r')
        content = file.read()
        file.close()
        print("\nFile content:\n")
        print(content)
    else:
        print("Error: The file '" + filename + "' does not exist.")

# Call the function
read_user_file()
