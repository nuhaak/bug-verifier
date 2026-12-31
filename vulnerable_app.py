import sys

if len(sys.argv) > 1:
    word= sys.argv[1] #first word after the script name
else:
    word= "nothing" #fallback if no argument given

print(f"You typed: {word}")

base_folder = "notes/"

file_path= base_folder + word

print(file_path)

with open(file_path, "r") as f:
    print(f.read())