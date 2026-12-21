def Multiplication(No1, No2):
    Result = No1 * No2
    return Result

def main():
    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))

    Ans = Multiplication(A, B)

    print("Multiplication is:", Ans)

if __name__ == "__main__":
    main()