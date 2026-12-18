def average_calculator():
    average = 0
    average_cal = 0
    num_am = 0
    print("Average score calculator")
    while True:
        x = input("Please put in a percentage or CALCULATE to get the result. ")
        if x == "CALCULATE":
            average_cal = average / num_am
            print("\nThe average is: " + str(average_cal) + "\n")
            break
        if x != "CALCULATE":
            num_am += 1
            try:
                average += int(x)
            except Exception as e:
                print("\nAn exception has occurred. " + str(e))

while True:
    print("AVERAGE_CALCULATOR")
    x = input("What would you like to do?").upper()
    if x == "AVERAGE_CALCULATOR":
        average_calculator()