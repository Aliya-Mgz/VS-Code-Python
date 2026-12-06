while True:
    try:
        num = int(input("Enter a number from 1 to 8 : "))
    except ValueError:
        print("Please enter a valid number")
        continue

    if 1 <= num <= 8:
        print("The number is within the range")
        for i in range(1, num + 1):
            print("#" * i)
        break
    else:
        print("The number is out of range")