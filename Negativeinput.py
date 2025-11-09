def repeat_num():
    n = int(input("Enter a number: "))
    if n < 0:
        print("Negative numbers are not allowed.")
        return
    else:
        print("You entered:", n)
        repeat_num()

repeat_num()

