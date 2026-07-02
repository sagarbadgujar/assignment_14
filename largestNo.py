MaxX = lambda no1,no2,no3:no1 if (no1 > no2 and no1 > no3) else (no2 if no2 > no3 else no3)
    
def main():
    print("Enter 1 No :")
    no1 = int(input())
    print("Enter 2 No :")
    no2 = int(input())
    print("Enter 3 No :")
    no3 = int(input())
    print("Max of",no1,",",no2," & ",no3,"is",MaxX(no1,no2,no3))
    
if __name__ == "__main__":
    main()        