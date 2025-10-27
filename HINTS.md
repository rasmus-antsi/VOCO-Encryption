# Encryption Challenge - Hints for Participants

## How to Give Hints

### Level 1 - Easy Hints (Give early):
- "Letters are shifted to different positions in the alphabet"
- "Look at what happens to 'a' and how it becomes different letters"
- "Not all lines use the same method"
- "Spaces are replaced with something else"

### Level 2 - Medium Hints (Give after 15 minutes):
- "It's like a Caesar cipher but with variations"
- "Each line uses a different shift amount"
- "Try looking at patterns in the first letters"
- "Spaces become symbols like _, -, ., *, ~, #, @, %, &"
- "Special Estonian characters (õ, ü, ä, ö) stay the same"

### Level 3 - Advanced Hints (Give if they're struggling):
- "Each line is shifted by a different amount (between 1-7 positions)"
- "The shift amount is based on the line number"
- "If 'a' becomes 'c', that's a shift of 2"
- "If 'a' becomes 'd', that's a shift of 3"
- "Keep Estonian characters untouched, only shift English letters"

### Level 4 - Almost Solution (Give last resort):
- "Shift amounts: Line 0 = 1, Line 1 = 2, Line 2 = 3, etc. (cycling 1-7)"
- "Underscores _ represent spaces on line 0"
- "Each line has its own spacing character pattern"
- "Formula: new_char = (old_char + shift_amount) % 26"

---

## Solution Explanation

### The Encryption Process:

**Step 1: Letter Shifting (Caesar Cipher)**
- Each standard letter (a-z, A-Z) is shifted forward in the alphabet
- The shift amount varies per line (1-7 positions)
- Estonian characters (õ, ü, ä, ö) are NOT shifted
- Example: shift of 3 means a→d, b→e, z→c

**Step 2: Space Replacement**
- Regular spaces are replaced with special characters
- Different lines use different spacing characters
- Spacing characters: _, -, ., *, ~, #, @, %, &
- Pattern cycles through these characters based on line number

**Step 3: No Reversal** (Unlike original version)
- The string is NOT reversed
- Order stays the same, only letters shift

### Pattern Details:

**Shift Pattern:**
- Line 0: shift by 1
- Line 1: shift by 2
- Line 2: shift by 3
- Line 3: shift by 4
- Line 4: shift by 5
- Line 5: shift by 6
- Line 6: shift by 7
- Line 7: shift by 1 (starts over)
- And so on...

**Spacing Character Pattern:**
- Cycles through: _, -, ., *, ~, #, @, %, &
- Each non-empty line uses the next character in sequence
- Line 0: _
- Line 1: - (skipped if empty)
- Line 2: .
- etc.

### Example Walkthrough:

**Original:** "Hello World"

**Line is index 5:**
- Shift amount = (5 % 7) + 1 = 6
- Spacing char = symbols[5] = ~
- "Hello" → shift by 6 → "Nkrru"
- " " → ~
- "World" → shift by 6 → "Cuxrj"
- **Encrypted:** "Nkrru~Cuxrj"

**To decrypt:**
- Shift back by 6
- Replace ~ with space
- **Decrypted:** "Hello World"

---

## Participant Tasks

Participants need to figure out:
1. Each line uses a different Caesar cipher shift
2. Spaces are replaced with special characters
3. The shift amount follows a pattern (line-based)
4. Estonian letters aren't shifted

Good luck! 🎯

