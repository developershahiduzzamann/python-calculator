def main():
    print("=== Python Calculator ===")
    print("Type your calculation (e.g., 5 + 10) or type 'exit' to quit.")

    while True:
        user_input = input("\nEnter calculation: ").strip()

        if user_input.lower() == "exit":
            print("Thank you! Goodbye.")
            break

        try:
            result = eval(user_input)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            print(f"Result: {result}")
        except Exception as e:
            print(f"Error: Invalid input ({e})")

if __name__ == "__main__":
    main()
