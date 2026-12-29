# ============================================================
# File: 05_first_non_repeating.py
# Topic: Find the first non-repeating character in a string
# ============================================================

def first_non_repeating_char(s):
    """
    Returns the first character that appears only once in the string.
    If no such character exists, returns None.

    Approach:
    1. Count frequency of every character using a dictionary
    2. Traverse the string again and return the first character whose frequency is 1
    """
    freq = {}

    # Count frequency of each character
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    # Find the first character with frequency 1
    for ch in s:
        if freq[ch] == 1:
            return ch

    return None


print(first_non_repeating_char("swiss"))        # w
print(first_non_repeating_char("programming"))  # p
print(first_non_repeating_char("aabbcc"))       # None


# -------------------- Practice Exercise --------------------
# Solve the same problem without using extra space (only if string contains lowercase letters)


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain how to find the first non-repeating character in a string.
Use the code in 05_first_non_repeating.py.

Also explain:
1. Why do we need two passes over the string?
2. Time and space complexity
3. Can we solve it using OrderedDict or other methods?
4. What if the string is very large?
5. Common interview variations of this problem
6. Dry run the example "swiss" step by step
"""

*************************************************************************************************************************************************************************************************************
*************************************************************************************************************************************************************************************************************
Topic: Find the First Non-Repeating Character in a String

 1. Explain How to Find the First Non-Repeating Character in a String
A **non-repeating character** is a character that appears only once in a given string.
The first non-repeating character is the first character from left to right whose frequency is exactly 1.

**Examples:**

- `swiss` → `w`
- `programming` → `p`
- `aabbcc` → No non-repeating character (`None`)

### Approach (Using Dictionary)

We use a dictionary to count the frequency of every character.

**Steps:**

1. Create an empty dictionary called `freq`.
2. Traverse the string and count each character.
3. Traverse the string again.
4. Check whether the frequency of each character is equal to 1.
5. Return the first character whose frequency is 1.
6. If no such character exists, return `None`.

### Python Code

```python
def first_non_repeating_char(s):
    freq = {}

    # Count frequency of each character
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    # Find the first character with frequency 1
    for ch in s:
        if freq[ch] == 1:
            return ch

    return None


print(first_non_repeating_char("swiss"))
print(first_non_repeating_char("programming"))
print(first_non_repeating_char("aabbcc"))
```

**Output:**

```text
w
p
None
```
*************************************************************************************************************************************************************************************************************
2. Why Do We Need Two Passes Over the String?
We need two passes because we must know the total frequency of every character before identifying the first non-repeating character.

### First Pass – Count Frequencies

We traverse the string and store the frequency of each character in a dictionary.

For example:

```python
s = "swiss"
```

Frequency dictionary:

```text
{
    's': 3,
    'w': 1,
    'i': 1
}
```

### Second Pass – Find the First Non-Repeating Character

We traverse the original string again from left to right.

- `s` → Frequency 3, skip.
- `w` → Frequency 1, return `w`.

**Final Answer:** `w`

The second pass is necessary to preserve the original order of characters.
*************************************************************************************************************************************************************************************************************
 3. Time and Space Complexity

### Time Complexity: O(n)

- First pass: Count the frequency of every character – O(n).
- Second pass: Find the first non-repeating character – O(n).
- Total time complexity: O(n).

### Space Complexity: O(k)

- We use a dictionary to store character frequencies.
- `k` represents the number of distinct characters.
- In the worst case, space complexity is O(n).

**Conclusion:** The dictionary approach is efficient because it processes the string in linear time.
*************************************************************************************************************************************************************************************************************
 4. Can We Solve It Using OrderedDict or Other Methods?
Yes. We can solve this problem using different approaches.

### Method 1: Using OrderedDict

`OrderedDict` from Python's `collections` module maintains insertion order and can store character frequencies.

```python
from collections import OrderedDict

def first_non_repeating_char(s):
    freq = OrderedDict()

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    for ch, count in freq.items():
        if count == 1:
            return ch

    return None


print(first_non_repeating_char("swiss"))
```

**Output:**

```text
w
```

### Method 2: Using count()

We can also use the built-in `count()` method.

```python
def first_non_repeating_char(s):
    for ch in s:
        if s.count(ch) == 1:
            return ch

    return None


print(first_non_repeating_char("swiss"))
```

**Output:**

```text
w
```

Note: The `count()` approach is less efficient because counting each character separately can take O(n²) time.
*************************************************************************************************************************************************************************************************************
 5. What If the String Is Very Large?
If the input string is very large, we should use an efficient frequency-counting approach.

**Recommended methods:**

1. Use a dictionary to count character frequencies.
2. Traverse the string only twice.
3. Avoid nested loops.
4. Avoid repeatedly using `count()`.
5. Use `collections.Counter` when convenient.

### Example Using Counter

```python
from collections import Counter

def first_non_repeating_char(s):
    freq = Counter(s)

    for ch in s:
        if freq[ch] == 1:
            return ch

    return None


print(first_non_repeating_char("programming"))
```

**Output:**

```text
p
```

**Complexity:**
- Time Complexity: O(n) average.
- Space Complexity: O(k).
*************************************************************************************************************************************************************************************************************
6. Common Interview Variations of This Problem

### Problem 1: Find the First Repeating Character

Find the first character that appears more than once.

```python
def first_repeating_char(s):
    seen = set()

    for ch in s:
        if ch in seen:
            return ch
        seen.add(ch)

    return None


print(first_repeating_char("programming"))
```

**Output:**

```text
r
```

### Problem 2: Find All Non-Repeating Characters

Find all characters that appear exactly once.

```python
def all_non_repeating(s):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    result = []

    for ch in s:
        if freq[ch] == 1:
            result.append(ch)

    return result


print(all_non_repeating("programming"))
```

**Output:**

```text
['p', 'o', 'a', 'i', 'n']
```

### Problem 3: Find the Character with Highest Frequency

Find the character that appears the maximum number of times.

```python
def highest_frequency(s):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    highest = max(freq, key=freq.get)

    return highest


print(highest_frequency("programming"))
```

**Output:**

```text
r
```
*************************************************************************************************************************************************************************************************************
 7. Dry Run the Example "swiss" Step by Step

**Input:**

```python
s = "swiss"
```

### Step 1: Count Character Frequencies

| Character | Frequency |
|---|---:|
| s | 3 |
| w | 1 |
| i | 1 |

### Step 2: Traverse the String Again

| Position | Character | Frequency | Action |
|---|---|---:|---|
| 0 | s | 3 | Skip |
| 1 | w | 1 | Return w |

### Step 3: Final Output

```text
First non-repeating character: w
```

The function returns `w` because it is the first character that appears exactly once.

Conclusion:
Finding the first non-repeating character is an important string-based problem in Data Structures and Algorithms.
The dictionary-based frequency-counting technique solves this problem efficiently using two passes over the string.
*************************************************************************************************************************************************************************************************************
*************************************************************************************************************************************************************************************************************


  
