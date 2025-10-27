# Encryption Explanation for Competition Organizer

## Quick Summary

Your encryption system uses a **modified Caesar cipher** where:

### What Happens to Each Line:

1. **Letter Shifting**
   - Each letter moves forward in the alphabet
   - Shift amount changes per line
   - `a` → `b` (shift 1), or `a` → `d` (shift 3), etc.

2. **Space Replacement**
   - Regular spaces ` ` become symbols
   - Different symbols for different lines: `_`, `-`, `.`, `*`, `~`, `#`, `@`, `%`, `&`

3. **Estonian Characters Untouched**
   - Letters like `õ`, `ü`, `ä`, `ö` stay the same
   - Makes it easier for Estonian speakers

### The Pattern:

Each line's encryption depends on its position (index):
- **Shift = (line_index % 7) + 1**
- **Spacing = symbols[line_index % 9]**

So line 0 uses shift 1 and `_`  
Line 1 uses shift 2 and `-`  
Line 2 uses shift 3 and `.`  
...and so on, cycling through

## Example:

**Original:** "Hello World"  
**Encrypted:** "Nkrru~Cuxrj"

- Letters shifted by 6 positions: H→N, e→k, l→r, o→u, W→C, etc.
- Space became tilde `~`
- Estonian chars would stay as-is

## Why This Works for Competition:

✅ **Not too hard** - Similar to classic Caesar cipher  
✅ **Multiple clues** - Each line is slightly different  
✅ **Visual hints** - Symbols replace spaces  
✅ **Solvable** - Pattern can be found through trial  
✅ **Educational** - Teaches string manipulation, loops, indexing

## Difficulty Assessment:

- **For 2-month Python learners:** 
  - Medium difficulty
  - Should take 20-40 minutes with hints
  - Shows understanding of: string methods, loops, modulo, char codes

## Giving Hints Strategy:

1. **Start broad:** "Letters are shifted, spaces are replaced"
2. **Add detail:** "Different shift for each line"
3. **Get specific:** "Shift is between 1-7 based on line number"
4. **Final push:** "Try shift of 1, 2, 3... find the pattern"

Good luck with your competition! 🎯

