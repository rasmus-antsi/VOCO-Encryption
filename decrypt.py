def decrypt_message(encrypted, shift_amount, spacing_char):
    """
    Decrypt a message by reversing the encryption
    """
    decrypted = []
    
    for char in encrypted:
        # Only shift standard ASCII letters (a-z, A-Z)
        if char.isalpha() and ord(char) < 128:
            # Shift back
            if char.islower():
                shifted = chr((ord(char) - ord('a') - shift_amount) % 26 + ord('a'))
            else:
                shifted = chr((ord(char) - ord('A') - shift_amount) % 26 + ord('A'))
            decrypted.append(shifted)
        elif char == spacing_char:
            # Restore original spaces
            decrypted.append(' ')
        else:
            # Keep special characters and punctuation as is
            decrypted.append(char)
    
    return ''.join(decrypted)


def decrypt_file(encrypted_file, spacing_chars):
    """
    Decrypt message.txt using the same pattern
    """
    with open(encrypted_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    decrypted_lines = []
    
    for idx, line in enumerate(lines):
        line = line.rstrip()
        if not line:
            decrypted_lines.append('')
            continue
        
        # Use the same shift and spacing pattern as encryption
        shift = (idx % 7) + 1
        spacing = spacing_chars[idx % len(spacing_chars)]
        
        decrypted = decrypt_message(line, shift, spacing)
        decrypted_lines.append(decrypted)
    
    return '\n'.join(decrypted_lines)


if __name__ == "__main__":
    spacing_chars = ['_', '-', '.', '*', '~', '#', '@', '%', '&']
    
    print("Decrypting message.txt...")
    decrypted = decrypt_file('message.txt', spacing_chars)
    print("\nDecrypted message:")
    print(decrypted)
    
    # Write to answer.txt to verify
    with open('decrypted_output.txt', 'w', encoding='utf-8') as f:
        f.write(decrypted)
    print("\nOutput written to decrypted_output.txt")
