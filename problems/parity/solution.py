def main():
    number = int(input())
    _, remainder = divmod(number, 2)
    print("EVEN" if remainder == 0 else "ODD")


if __name__ == "__main__":
    main()
### Just for testing purposes, you can run the main function directly
### for test second time
