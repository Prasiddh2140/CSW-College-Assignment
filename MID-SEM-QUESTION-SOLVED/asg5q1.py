students=["alice","bob","charlie","david", "eva"]
with open("students.txt", "w")as file:
    for name in students:
        file.write(name+"\n")
print("File students.txt created succesfully")
with open("students.txt","r")as file:
    content = file.read()
    print("Contents of the file:")
    print(content.strip())        
        