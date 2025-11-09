array = list(map(int,input("Enter 5 numbers: ").split()))
key = int(input("Enter key"))
if key in array:
             print("Key exists")
else:
    print("Key does not exist")
