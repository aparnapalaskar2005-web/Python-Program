def main():
    No = int(input("enter a number:"))
    

    print("Data type:", type(No))
    print("Memory Address:", id(No))
    print("Size:", No.__sizeof__())

if __name__ == "__main__":
    main()

