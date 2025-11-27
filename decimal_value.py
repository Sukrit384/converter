decimal_value = int(input("Enter a decimal number: "))

if decimal_value == 0:
    print("no binary value for 0")
else:
    binary_digits = []
    temp_number = decimal_value
    
    while temp_number > 0:
        remainder = temp_number % 2
        binary_digits.append(str(remainder))
        temp_number = temp_number // 2
    binary_representation = "".join(binary_digits[::-1])
    print(f"The binary representation is: {binary_representation}")
