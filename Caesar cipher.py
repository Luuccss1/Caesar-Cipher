print("Write the message you want to cypher: ")
message = input()
print("Choose a shift value:")
shift = int(input())

encrypted_message = [] * len(message)

#apply the shift to the message to encrypt it
for i in message:
    # Subtract 65 to get 0-25 range, shift, then add 65 back
    if i.isupper():
        encrypted_letter = ((ord(i) - 65 + shift)%26) + 65
        encrypted_message.append(chr(encrypted_letter))
    # Subtract 97 to get 0-25 range, shift, then add 97 back
    elif i.islower:
        encrypted_letter = ((ord(i) - 97 + shift)%26) + 97
        encrypted_message.append(chr(encrypted_letter))
    else:
        # Keep spaces and punctuation as they are
        encrypted_message.append(i)

print("Your encrypted message is:" + "".join(encrypted_message))