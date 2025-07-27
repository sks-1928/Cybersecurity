import random
import string
import os


chars = " " + string.whitespace + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
Key = chars.copy()
random.shuffle(Key)


#print(chars)
#print(Key)

def encrypt_message(message):
    cipher_text = ""
    for ch in message:
        if ch in chars:
            index = chars.index(ch)
            cipher_text += Key[index]
        else:
            cipher_text += ch
    return cipher_text

def decrypt_message(cipher):
    decrypted_text = ""
    for ch in cipher:
        if ch in Key:
            index = Key.index(ch)
            decrypted_text += chars[index]
        else:
            decrypted_text += ch
    return decrypted_text

def encrypt_file(file_path):
    if not os.path.exists(file_path):
        print(" File not found.")
        return
    with open(file_path, "r") as f:
        content = f.read()
    encrypted = encrypt_message(content)
    encrypted_path = file_path.replace(".txt", "_encrypted.txt")
    with open(encrypted_path, "w") as f:
        f.write(encrypted)
    print(f" File encrypted and saved as: {encrypted_path}")

def decrypt_file(file_path):
    if not os.path.exists(file_path):
        print(" File not found.")
        return
    with open(file_path, "r") as f:
        encrypted_content = f.read()
    decrypted = decrypt_message(encrypted_content)
    decrypted_path = file_path.replace(".txt", "_decrypted.txt")
    with open(decrypted_path, "w") as f:
        f.write(decrypted)
    print(f" File decrypted and saved as: {decrypted_path}")

last_encrypted_message = ""


print("Welcome to AI CyberBot!")
while True:
    print("\nChoose an option:")
    print("1. Encrypt a message")
    print("2. Decrypt a message")
    print("3. Encrypt a text file and save")
    print("4. Decrypt a file(Note: file must be encrypted.txt)")
    print("5. Exit")
    
    choice = input("Enter your choice (1/2/3/4/5): ")

    if choice == "1":
        msg = input("Enter the message to encrypt: ")
        last_encrypted_message = encrypt_message(msg)
        print(" Encrypted:", last_encrypted_message)
        msg_input =input("Do you want to decrypt message(yes/no): ").strip().lower() 
        if msg_input in ["yes", "y"]:
             decrypt_msg  = decrypt_message(last_encrypted_message)
             print(" Decrypted:", decrypt_msg)

    elif choice == "2":
       input_msg = input("Enter the encrypted message to decrypt: ").strip()
       decrypted = decrypt_message(input_msg)
       print(" Decrypted:", decrypted)


    elif choice == "3":
        path = input("Enter the full path to your .txt file to encrypt: ")
        encrypt_file(path)
        get_info = input("\nDo you want to see decrypted file? (yes/no): ").strip().lower()
        if get_info in ["yes" , "y"]:
            path = input("Enter the full path to the encrypted .txt file: ")
            decrypt_file(path)
        else:
            pass
            #path = input("Enter the full path to the encrypted .txt file: ")
             #decrypt_file(path)

    elif choice == "4":
        path = input("Enter the full path to the encrypted .txt file: ")
        decrypt_file(path)

    elif choice == "5":
        print(" Exiting CyberBot. Stay safe!")
        break

    else:
        print(" Invalid choice. Please try again.")
