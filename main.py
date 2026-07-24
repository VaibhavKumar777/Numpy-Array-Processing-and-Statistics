import process

while True:
    print("=====Array Processing and Stats====\n")
    print()
    print("Please load the dataset first\n")
    data = input("Please enter the dataset name with extension: ")
    process.load_data(data)
    try:
        user = int(input("Please choose\n" \
        "1. Display Basic Information\n" \
        "2. Display Statistics\n" \
        "3. Filter Data\n" \
        "4. Slicing\n" \
        "5. Transforming\n"
        "6.Exit\n"))
        if user==1:
            process.basic_info()
        elif user==2:
            process.statistics()
        elif user==3:
            try:
                fil = int(input("Enter the number you wanna mask: "))
                process.filtering(fil)
            except ValueError:
                print("Please enter a integer only")
        elif user==4:
            try:
                fil = int(input("Slicing Using\n" \
                "1. Row\n" \
                "2. Column\n" \
                "3. Row Range\n" \
                "4. Column Range\n" \
                "5. Back\n"))
                process.slicing(fil)
            except ValueError:
                print("Please Enter a integer only\n")
        elif user==5:
                    try:
                        fil = int(input("Transform Using\n" \
                        "1. Transpose\n" \
                        "2. Reshaped\n" \
                        "3. Flatten\n" \
                        "4. Back\n"))
                        process.transform(fil)
                    except ValueError:
                        print("Please Enter a integer only\n")
        elif user==6:
             print("Thanks for using\n")
             break
        else:
             print("Please enter a number between 1-6 only\n")
    except ValueError:
        print("Please Enter a integer only\n")