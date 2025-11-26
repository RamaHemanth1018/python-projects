alphabet = ["a","b", "c", "d", "e", "f", "g","h", "i","j", "k","l", "m","n", "o","p", "q","r", "s","t", "u","v", "w","x", "y", "z" ]

direction = input("Do you want to 'encode' or 'decode' the message:\n").lower()
text = input("Type your message\n").lower()
shift = int(input("Type the number of shift\n"))


# encrypted =[]
# decrypted =[]
# def encrypt(original_text, original_shift):
#     for letter in original_text:
#         if letter in alphabet:
#             old_index = alphabet.index(letter)
#             new_index = (old_index + original_shift) % 26
#             encrypted.append(alphabet[new_index])
#         else:
#             encrypted.append(letter)
#
#     encrypted_word = "".join(encrypted)
#     print(encrypted_word)
#
# def decrypt(original_text, original_shift):
#     for letter in original_text:
#         if letter in alphabet:
#             old_index = alphabet.index(letter)
#             new_index = (old_index - original_shift) % 26
#             decrypted.append(alphabet[new_index])
#         else:
#             decrypted.append(letter)
#
#     decrypted_word = "".join(decrypted)
#     print(decrypted_word)


def ceaser(original_text, original_shift, encode_or_decode):
    output_letter = ""
    for letter in original_text:
        if encode_or_decode == "decode":
         original_shift *= -1

        shifted_position = alphabet.index(letter) + original_shift
        shifted_position = shifted_position % len(alphabet)
        output_letter += alphabet[shifted_position]
    print(f"here is you {encode_or_decode}d result: {output_letter}")

ceaser(original_text=text, original_shift=shift, encode_or_decode=direction)