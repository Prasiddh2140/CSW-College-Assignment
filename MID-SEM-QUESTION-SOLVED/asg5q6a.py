current_date = input("Enter today's date: ")
note = input("Enter your diary note: ")

try:
    # Try opening the file in read mode ('r') to check if it already exists
    with open("diary.txt", "r") as file:
        print("The file 'diary.txt' already exists. Avoiding overwriting previous content.")

except FileNotFoundError:
    # If opening in 'r' mode fails, the file does not exist yet—so create it safely!
    with open("diary.txt", "w") as file:
        file.write("Date: " + current_date + "\n")
        file.write(note + "\n")
    print("Diary entry saved successfully in 'diary.txt'.")