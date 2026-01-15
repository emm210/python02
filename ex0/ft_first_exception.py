def check_temperature(temp_str) :
    try :
        temp_str = int(temp_str)
    except :
        print(f"Error: '{temp_str}' is not a valid number")
    else :
        if temp_str < 0 :
            print(f"Error: {temp_str}°C is too cold for plants (min 0°C)")
        elif temp_str > 40 :
            print(f"Error: {temp_str}°C is too hot for plants (max 40°C)")
        else :
            print(f"Temperature {temp_str}°C is perfect for plants!")

def test_temperature_input() :

    for i in range(1, 5) :
        temp = input("Testing temperature: ")
        check_temperature(temp)
        print("\n")
    print("All tests completed - program didn't crash!")

test_temperature_input()