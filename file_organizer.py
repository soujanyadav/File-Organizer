import os
import shutil


def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print("Folder does not exist.")
        return

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        # Get file extension
        file_extension = os.path.splitext(file_name)[1]

        # Skip files without an extension
        if not file_extension:
            continue

        # Remove the dot from extension
        extension_folder = file_extension[1:].lower()

        # Create folder if it does not exist
        destination_folder = os.path.join(folder_path, extension_folder)
        os.makedirs(destination_folder, exist_ok=True)

        # Destination path
        destination_path = os.path.join(destination_folder, file_name)

        # Handle existing files without overwriting
        if os.path.exists(destination_path):
            base_name, extension = os.path.splitext(file_name)
            counter = 1

            while os.path.exists(destination_path):
                new_file_name = f"{base_name}_{counter}{extension}"
                destination_path = os.path.join(
                    destination_folder, new_file_name
                )
                counter += 1

        # Move the file
        shutil.move(file_path, destination_path)

        print(f"Moved: {file_name} -> {extension_folder}/")


if __name__ == "__main__":
    folder = input("Enter the folder path to organize: ")
    organize_files(folder)
    print("File organization completed!")

    