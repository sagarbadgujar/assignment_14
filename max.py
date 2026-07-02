MaxX = lambda no1,no2:no1 if no1 > no2 else no2
    
def main():
    print("Enter 1 No :")
    no1 = int(input())
    print("Enter 2 No :")
    no2 = int(input())
    print("Max of",no1," & ",no2,"is",MaxX(no1,no2))
    
if __name__ == "__main__":
    main()        