while True:
    calc = input("Enter calculation (or 'exit' to quit): ")

    if calc.lower() == "exit":
        print("Goodbye!")
        break

    try:
        result = eval(calc)
        print("Result:", int(result) if result == int(result) else result)
    except:
        print("Invalid input, try again.")
