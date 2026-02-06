class Directory:
    def __init__(self, name):
        self.name = name
        self.files = []
        self.subdirectories = []

    def find_directory(self, name):
        if self.name == name:
            return self
        for sub in self.subdirectories:
            found = sub.find_directory(name)
            if found:
                return found
        return None


class FileSystem:
    def __init__(self):
        self.root = Directory("root")

    def create_directory(self, parent_name, dir_name):
        parent = self.root.find_directory(parent_name)
        if not parent:
            print("Parent directory not found!")
            return
        parent.subdirectories.append(Directory(dir_name))
        print("Directory created successfully.")

    def create_file(self, dir_name, file_name):
        directory = self.root.find_directory(dir_name)
        if not directory:
            print("Directory not found!")
            return
        directory.files.append(file_name)
        print("File created successfully.")

    def delete_file(self, dir_name, file_name):
        directory = self.root.find_directory(dir_name)
        if not directory:
            print("Directory not found!")
            return
        if file_name in directory.files:
            directory.files.remove(file_name)
            print("File deleted successfully.")
        else:
            print("File not found!")

    def _delete_directory(self, parent, dir_name):
        for sub in parent.subdirectories:
            if sub.name == dir_name:
                parent.subdirectories.remove(sub)
                return True
            if self._delete_directory(sub, dir_name):
                return True
        return False

    def delete_directory(self, dir_name):
        if dir_name == "root":
            print("Cannot delete root directory!")
            return
        if self._delete_directory(self.root, dir_name):
            print("Directory deleted successfully.")
        else:
            print("Directory not found!")

    def search_file(self, file_name):
        stack = [self.root]
        while stack:
            current = stack.pop()
            if file_name in current.files:
                print(f"File found in directory: {current.name}")
                return
            stack.extend(current.subdirectories)
        print("File not found!")

    def display(self):
        self._display_helper(self.root, 0)

def _display_helper(self, directory, level):
    print("  " * level + "|-- " + directory.name)

    for file in directory.files:
        print("  " * (level + 1) + "|-- " + file)

    for sub in directory.subdirectories:
        self._display_helper(sub, level + 1)



