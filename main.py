print("PROGRAM STARTED SUCCESSFULLY")

from file_system import FileSystem

def main():
    fs = FileSystem()

    while True:
        print("\n--- File Directory Structure Simulator ---")
        print("1. Create Directory")
        print("2. Create File")
        print("3. Delete File")
        print("4. Delete Directory")
        print("5. Search File")
        print("6. Display Structure")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            parent = input("Enter parent directory: ")
            name = input("Enter new directory name: ")
            fs.create_directory(parent, name)

        elif choice == "2":
            dir_name = input("Enter directory name: ")
            file_name = input("Enter file name: ")
            fs.create_file(dir_name, file_name)

        elif choice == "3":
            dir_name = input("Enter directory name: ")
            file_name = input("Enter file name: ")
            fs.delete_file(dir_name, file_name)

        elif choice == "4":
            dir_name = input("Enter directory name: ")
            fs.delete_directory(dir_name)

        elif choice == "5":
            file_name = input("Enter file name: ")
            fs.search_file(file_name)

        elif choice == "6":
            fs.display()

        elif choice == "0":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
