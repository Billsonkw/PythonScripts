import os
import sys
import fnmatch
import chardet



def search_files(root_path, search_value):
    matching_files = []
    for root, dirs, files in os.walk(root_path):
        for file in files:
            if fnmatch.fnmatch(file, pattern):
                full_path = os.path.normpath(os.path.join(root, file))
                #encoding = chardet.detect(full_path)
                #print(f"Searching in file: {full_path}")
                try:
                    with open(full_path, 'r') as file:
                        contents = file.read()
                        index = contents.find(search_value)
                        if index != -1:
                            print(f"'{search_value}' found at index: {index} in file: {full_path}")
                        #print(contents)
                except FileNotFoundError:
                    print(f"Error: The file '{file}' was not found.")
                except Exception as e:
                    print(f"An error occurred: {e} in file: {full_path}")
            #if search_value in file:
            #    matching_files.append(os.path.join(root, file))
    return matching_files

root_path = "C:/temp"
search_value = "Notes"
pattern = "*.txt"

matching_files = search_files(root_path, search_value)

for file in matching_files:
    print(file)
