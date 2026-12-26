print("=================================")
print("      UNIT CONVERTER SYSTEM")
print("=================================")

while True:
    print("\n Select a converter catergory:")
    print("1. Kilometers and Miles.")
    print("2. kilograms and pound.")
    print("3. Celcius and Fahrenheit.")
    print("4. Exit")
    
    choice = input("\n Enter your converter choice(1-4):")
    
    if choice == "1":
        
        print("\n1. Kilometers to Miles")
        print("2. Miles to Kilometers")
        
        option =input("Choose conversion (1 or 2):")
        
        value = float(input("Enter value: "))
        
        if option == "1":
            result = value * 0.621371
            print("Result:", round(result, 2), "Miles")
            
        elif option == "2":
            result = value * 1.60934
            print("Result:", round(result, 2), "Kilometers")
        else:
            print("\nInvalid input")
    elif choice == "2":
        print("1. Kilograms to Pound")
        print("2. Pounds to Kilograms")
        
        
        option =input("Choose conversion (1 or 2):")
                
        value = float(input("Enter value: "))
        
        if option == "1":
            result = value * 0.556
            print("Result:", round(result, 2), "Pounds")
            
        elif option == "2":
            result = value * 1.23
            print("Result:", round(result, 2), "Kilograms")
            
        else:
            print("\n Invalid input value! Insert a correct one.")
            
    elif choice == "3":
        print("\n1. Celcius to Fahrenheit")
        print("1. Fahrenheit to Celcius")
        
        option = input("Choose a conversion (1 or 2):")
        
        value = float(input("Enter value: "))
        
        if option == "1":
            result = (value * 9/5) + 32
            print("Result:", round(result, 2), "Fahrenheit")
            
        elif option == "2":
            result = (value - 32) / (9/5)
            print("Result:", round(result, 2), "Celcius")
            
        else:
            print("\n Invalid input! Enter a valid value.")
            

    elif choice == "4":
        print("\nThank You for using Tilar's Converter system, see u again soon.")
                    
    else:
        print("\nInvalid input. Enter (1-4)")