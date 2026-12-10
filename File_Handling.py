import csv
import json
from pathlib import Path
import shutil
from pypdf import PdfReader
from docx import Document

# ((How to use write on a file)) (A)

# file = open("Test.txt", "w", encoding = "utf-8")

# file.write("Hello World !\n")
# file.write("Learning File Handling")

# file.close()

# =========================================================

# ((How to read a file)) (B)

# file = open("Test.txt", "r", encoding = "utf-8")

# content = file.read()

# print(content)

# file.close()

# =========================================================

# ((How to use write on CSV files)) (C)

# info = [
#     ["Name", "Age", "Score"],
#     ["Mahan", 19, 16.75],
#     ["Daniyal", 23, 18.5]
# ]

# with open("Test.csv", "w", newline = "", encoding = "utf-8") as file :

#     wrote_content = csv.writer(file)

#     wrote_content.writerows(info)

# =========================================================

# ((How to read CSV files)) (D)

# with open("Test.csv", "r", encoding = "utf-8") as file :

#     reader = csv.reader(file)

#     for row in reader:
#         print(row)

# =========================================================

# ((How to use JSON library)) (E)

# user = {
#     "name" : "Mahan",
#     "age" : 19,
#     "known_languages" : ["Python", "Java", "JavaScript"]
# }

# with open("Test.json", "w", encoding = "utf-8") as file :
#     json.dump(user, file, indent = 4, ensure_ascii = False)

# =========================================================

# ((How to read the json file we created)) (F) 

# with open("Test.json", "r", encoding = "utf-8") as file :
#     data = json.load(file)

# print(data)
# print(data["name"])
# print(data["known_languages"][1])

# =========================================================

# ((How to work with binary files)) (G)

# with open("Test.jpg", "rb") as source :

#     data = source.read()

# with open("Test1.jpg", "wb") as destination : 

#     destination.write(data)

# ========================================================

# ((Introducing "pathlib" library)) (H)

# path = Path("Test.txt")

# print(path.exists())
# print(path.name)
# print(path.suffix)
# print(path.parent)

# ========================================================

# ((Additional options of pathlib library)) (I)

# folder = Path("new_folder")

# folder.mkdir(exist_ok = True)

# =======================================================

# (("shutil" library)) (J)

# shutil.copy("Test.txt", "copy.text")

# =======================================================

# reader = PdfReader("Multiplexer.pdf")

# print(len(reader.pages))
# print(reader.pages[0].extract_text())

# =======================================================

# doc = Document()

# doc.add_heading("Python Report", 0)
# doc.add_paragraph("Hello World !")
# doc.save("report.docx")

# =======================================================

# THANKS FOR YOUR ATTENTION :)
















