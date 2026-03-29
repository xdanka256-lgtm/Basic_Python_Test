
archive = set()
duplicate = False

while True:
    user_input = input("Enter string: ")
    if user_input == "quit":
        break

    if user_input in archive:
        duplicate = True
    else:
        archive.add(user_input)

if duplicate:
    print("There were duplicates")
else:
    print("There were no duplicates")
