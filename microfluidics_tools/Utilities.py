import os

# Source directory containing folders whose names you want to copy
start_source = r"E:\Data\231004_YC"

# Destination directory where you want to copy the folder names
end_source = r"E:\Data\231011_YC"


def copy_dir(source_directory = start_source, destination_directory= end_source):

    # Ensure the destination directory exists, create it if necessary
    if not os.path.exists(destination_directory):
        os.makedirs(destination_directory)

    # Walk through the source directory and copy its structure
    for root, directories, _ in os.walk(source_directory):
        for directory in directories:

            source_dir = os.path.join(root, directory)
            destination_dir = os.path.join(destination_directory, os.path.relpath(source_dir, source_directory))

            # Create the corresponding directory structure in the destination directory
            os.makedirs(destination_dir, exist_ok=True)

    print("Folder names copied successfully.")


copy_dir()