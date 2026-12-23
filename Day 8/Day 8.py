#simple function 

# def Greet():
#     print("Hello, welcome to the program!")
#     print ("how are you doing today?")
#     print ("how is the weather today?")
    
# Greet()

#function with parameters

# def greet_with_name(name):
#     print (f"Hello {name}, welcome to the program!")
#     print (f"it's time to have fun {name}")
    
# greet_with_name("hafeez")

# function with more than one parameter

# def greet_with(name, location):
#     print (f"Hello {name}")
#     print (f"what is it in {location}")
    
# greet_with("Hafeez", "Rawalpindi")

# area calc exercise

# import math
# def paint_calc(height, width, cover):
#     area = height * width
#     num_of_cans = math.ceil(area / cover)
#     print(f"You'll need 34 {num_of_cans} cans of paint")
    
    
# test_h = int(input("Height of the wall : "))
# test_w = int(input("Width of the wall : "))

# Coverage = 5
# paint_calc(height=test_h, width=test_w, cover=Coverage)

# prime number checker


# def prime_checker(number):
#     is_prime = True
#     for i in range(2, number):
#         if number % i == 0:
#             is_prime = False
#     if is_prime:
#         print("It's a Prime Number. ")
#     else:
#         print("It's not a Prime Number. ")
        
# n = int(input("Check this number: "))
# prime_checker(number=n)

# Caesar Cipher

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
            'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def caesar(start_text, shift_amount, cipher_direction):
    end_text = ""
    if cipher_direction == "decode":
        shift_amount *= -1
    for char in start_text:
        if char in alphabet:
            position = alphabet.index(char)
            new_position = position + shift_amount
            end_text += alphabet[new_position]
        else:
            end_text += char
    print(f"Here's the {cipher_direction}d result: {end_text}")

should_end = False
while not should_end:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))
    shift = shift % 26

    caesar(start_text=text, shift_amount=shift, cipher_direction=direction)

    restart = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n")
    if restart == "no":
        should_end = True
        print("Goodbye")

