def encrypt_message(text, shift_amount, spacing_char=' '):
    encrypted = []
    
    for char in text:
        # Only shift standard ASCII letters (a-z, A-Z)
        if char.isalpha() and ord(char) < 128:
            if char.islower():
                shifted = chr((ord(char) - ord('a') + shift_amount) % 26 + ord('a'))
            else:
                shifted = chr((ord(char) - ord('A') + shift_amount) % 26 + ord('A'))
            encrypted.append(shifted)
        elif char == ' ':
            # Use spacing character instead of space
            encrypted.append(spacing_char)
        else:
            # Keep special characters (õ, ü, ä, ö) and punctuation as is
            encrypted.append(char)
    
    return ''.join(encrypted)


if __name__ == "__main__":
    # Read answer.txt and encrypt each line differently
    with open('answer.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    encrypted_lines = []
    spacing_chars = ['_', '-', '.', '*', '~', '#', '@', '%', '&']
    
    for idx, line in enumerate(lines):
        line = line.rstrip()
        if not line:
            encrypted_lines.append('')
            continue
        
        # Use line number as shift amount (varies per verse)
        shift = (idx % 7) + 1  # Shift between 1-7
        spacing = spacing_chars[idx % len(spacing_chars)]
        
        encrypted = encrypt_message(line, shift, spacing)
        encrypted_lines.append(encrypted)
    
    # Write to message.txt
    with open('message.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(encrypted_lines))
    
    print("Encryption complete! Check message.txt")
    print("\nFirst few encrypted lines:")
    for i, line in enumerate(encrypted_lines[:5]):
        if line:
            print(f"{i+1}. {line}")
