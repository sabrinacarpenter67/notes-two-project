import os

science_notes = ["Plants need sunlight and water\n",
                 "The Earth moves around the Sun\n",
                 "Water can change into ice and steam\n"]

math_notes = ["Addition means finding the total\n",
              "Subtraction means taking away\n",
              "Multiplication is repeated addition\n"]

with open("science-notes.txt", "w") as f:
    f.writelines(science_notes)

with open("math-notes.txt", "w") as f:
    f.writelines(math_notes)

with open("science-notes.txt", "r") as f:
    for line in f:
        print(line.strip())

with open("math-notes.txt", "r") as f:
    for line in f:
        splitted_line = line.split()
        print(len(splitted_line), "words->", line.strip())

output_file_name = "all-study-notes.txt"
os.path.exists(output_file_name)
if os.path.exists(output_file_name):
    print("The merged file exists.")
else:
    print("the merged file does not exist.")

if os.path.exists(output_file_name):
    os.path.remove(output_file_name)
    print("Merged file deleted.")
else:
    print("No merged file to remove")

merged_file = open(output_file_name, "w")
with open("science-notes.txt", "r") as f:
    science_notes = f.readlines()
with open("math-notes.txt", "r") as f:
    math_notes = f.readlines()
merged_file.write("SCIENCE NOTES: ")
merged_file.writelines(science_notes)
merged_file.write("MATH NOTES: ")
merged_file.writelines(math_notes)
merged_file.close()

with open(output_file_name, "r") as f:
    for line in f:
        print(line)