def display_menu():
    print("\nBitwise Operations Menu:")
    print("1. AND (&)")
    print("2. OR (|)")
    print("3. XOR (^)")
    print("4. NOT (~)")
    print("5. LEFT SHIFT (<<)")
    print("6. RIGHT SHIFT (>>)")
    print("7. Exit")


def to_binary(n, width=8):
    return format(n if n >= 0 else (1 << width) + n, f'0{width}b')


def main():
    while True:
        display_menu()
        choice = input("Select an operation (1-7): ")

        if choice == '7':
            print("Exiting the program.")
            break

        if choice in ['1', '2', '3', '5', '6']:
            try:
                a = int(input("Enter first integer (a): "))
                b = int(input("Enter second integer (b): "))
            except ValueError:
                print("Invalid input! Please enter integers only.")
                continue

        elif choice == '4':  # NOT operation (unary)
            try:
                a = int(input("Enter an integer (a): "))
            except ValueError:
                print("Invalid input! Please enter integers only.")
                continue

        # Perform operations
        if choice == '1':
            result = a & b
            print(f"\n{a} & {b} = {result}")
        elif choice == '2':
            result = a | b
            print(f"\n{a} | {b} = {result}")
        elif choice == '3':
            result = a ^ b
            print(f"\n{a} ^ {b} = {result}")
        elif choice == '4':
            result = ~a
            print(f"\n~{a} = {result}")
            print(f"Binary: ~{to_binary(a)} = {to_binary(result)}")
            continue
        elif choice == '5':
            result = a << b
            print(f"\n{a} << {b} = {result}")
        elif choice == '6':
            result = a >> b
            print(f"\n{a} >> {b} = {result}")
        else:
            print("Invalid choice. Please select from 1 to 7.")
            continue

        # Show decimal and binary
        print(f"Decimal: {result}")
        print(f"Binary:  {to_binary(result)}")


if __name__ == "__main__":
    main()
