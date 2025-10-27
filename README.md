# Encryption Challenge - Beginner Friendly

A simple encryption/decryption system perfect for Python beginners!

## Files

- `encrypt.py` - Encrypts messages
- `decrypt.py` - **SOLUTION** (decrypts messages - keep this secret!)
- `main.py` - Demo script
- `test_challenge.py` - Create custom challenge messages

## Quick Start

### Create a Challenge:

Edit `test_challenge.py` and change the message:
```python
secret_message = "Your challenge message here"
```

Then run:
```bash
python3 test_challenge.py
```

Copy the encrypted output and give it to participants!

### Verify Solutions:

```bash
python3 decrypt.py
# Paste the encrypted message
```

## How It Works

The encryption uses **3 simple steps**:

1. **Letter Shifting**: Each letter moves forward by 3 positions
   - a → d, b → e, c → f, ..., z → c
   - A → D, B → E, etc.

2. **Space Replacement**: Spaces become underscores

3. **String Reversal**: The entire string is reversed

## Hints You Can Give (from easiest to hardest):

1. "Try reading the string backwards"
2. "Look at how 'a' relates to 'd'"
3. "Spaces aren't spaces anymore"
4. "Try shifting each letter back"
5. "The encryption has exactly 3 steps"

## Example

**Original**: `Hello World`  
**Encrypted**: `kW_GRUFKHO_gdq`  
**How**: "Hello World" → shifts letters → "Khoor_Zruog" → reversed → "kW_GRUFKHO_gdq"

## For Beginners

This challenge is designed for people learning Python! You'll practice:
- String manipulation
- Character encoding (ASCII)
- Loops and conditionals
- Algorithmic thinking

Good luck! 🎯
