# function definitions

def functionOne():
    print("My Student ID is darhym6254")

def functionTwo():
    num1 = int(input("Please enter a number: "))
    num2 = int(input("Please enter a number: "))
    theSum = num1 + num2
    print(f"The sum of {num1} and {num2} is {theSum}.")
    return theSum

def functionThree(theSum):
    if theSum > 5:
        print("The sum is greater than 5.")
    else:
        print("The sum is 5 or less.")
    return 6254

def main():
    functionOne()  # call functionOne to print student ID
    mySum = functionTwo()  # call functionTwo to get two numbers and their sum
    myResult = functionThree(mySum)  # pass the sum to functionThree for comparison
    print(f"functionThree returned the value of {myResult}.")  # print what functionThree returned

main()
