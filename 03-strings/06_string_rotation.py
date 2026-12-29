# ============================================================
# File: 06_string_rotation.py
# Topic: Check if one string is a rotation of another
# ============================================================

def is_rotation(s1, s2):
    """
    Checks whether s2 is a rotation of s1.

    Example:
    s1 = "ABCD"
    s2 = "CDAB"  → True (because CDAB is a rotation of ABCD)

    Approach:
    - If lengths are different → False
    - Concatenate s1 with itself → s1 + s1
    - Check if s2 is a substring of (s1 + s1)
    """
    if len(s1) != len(s2):
        return False

    return s2 in (s1 + s1)


print(is_rotation("ABCD", "CDAB"))     # True
print(is_rotation("ABCD", "ACBD"))     # False
print(is_rotation("waterbottle", "erbottlewat"))  # True


# -------------------- Practice Exercise --------------------
# Write a version that also returns the number of rotations needed


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain the string rotation problem in detail.
Use the code in 06_string_rotation.py.

Please cover:
1. Why does concatenating the string with itself work?
2. Dry run with example "ABCD" and "CDAB"
3. Time and space complexity
4. Edge cases (empty strings, single character, etc.)
5. Is there any other way to solve this problem?
6. Related interview questions
"""

**********************************************************************************************************************************************************************************************************
**********************************************************************************************************************************************************************************************************
Topic: Check Whether One String Is a Rotation of Another

1. Explain the String Rotation Problem in Detail
A String Rotation means rearranging the characters of a string by moving some characters from the beginning to the end or from the end to the beginning without changing their relative order.
We need to check whether one string is a rotation of another string.

**Examples:**

- `ABCD` and `CDAB` → True
- `ABCD` and `ACBD` → False
- `waterbottle` and `erbottlewat` → True

### Python Code

```python
def is_rotation(s1, s2):
    """
    Checks whether s2 is a rotation of s1.
    """

    if len(s1) != len(s2):
        return False

    return s2 in (s1 + s1)


print(is_rotation("ABCD", "CDAB"))
print(is_rotation("ABCD", "ACBD"))
print(is_rotation("waterbottle", "erbottlewat"))
```

**Output:**

```text
True
False
True
```

### Explanation

1. First, compare the lengths of both strings.
2. If their lengths are different, return `False`.
3. Concatenate the first string with itself using `s1 + s1`.
4. Check whether the second string exists inside the concatenated string.
5. If it exists, return `True`.
6. Otherwise, return `False`.
**********************************************************************************************************************************************************************************************************
 2. Why Does Concatenating the String with Itself Work?
Concatenating a string with itself helps us identify all possible rotations of the original string.

**Example:**

```python
s1 = "ABCD"

result = s1 + s1

print(result)
```

**Output:**

```text
ABCDABCD
```

All possible rotations of `ABCD` are:

| Rotation | Result |
|---|---|
| 0 rotations | ABCD |
| 1 rotation | BCDA |
| 2 rotations | CDAB |
| 3 rotations | DABC |

All these rotations appear as continuous substrings inside `ABCDABCD`.
Therefore, if `s2` is found inside `s1 + s1`, it is a valid rotation of `s1`.
**Key Point:** Every rotation of a string of length n can be found as a substring in the concatenated string.
**********************************************************************************************************************************************************************************************************
3. Dry Run with Example "ABCD" and "CDAB"

**Input:**

```python
s1 = "ABCD"
s2 = "CDAB"
```

### Step 1: Check String Lengths

```python
len(s1) = 4
len(s2) = 4
```

Both strings have equal lengths.
Therefore, continue to the next step.

### Step 2: Concatenate the First String with Itself

```python
s1 + s1 = "ABCDABCD"
```

### Step 3: Check Whether s2 Exists

```python
"CDAB" in "ABCDABCD"
```

Result:

```text
True
```

### Step 4: Final Output

```text
True
```
**Explanation:** `CDAB` is a rotation of `ABCD` because the first two characters `AB` are moved to the end.
**********************************************************************************************************************************************************************************************************
 4. Time and Space Complexity

### Time Complexity: O(n)

- Checking the lengths takes O(1).
- Concatenating the strings takes O(n).
- Searching for the second string takes O(n) in the usual complexity analysis of this approach.
- Overall time complexity is O(n).

### Space Complexity: O(n)

- Concatenating the first string with itself creates a new string.
- The new string requires O(n) extra space.

**Conclusion:** The string concatenation approach provides an efficient solution with linear time and space complexity.
**********************************************************************************************************************************************************************************************************
5. Edge Cases

We should consider different edge cases while solving the string rotation problem.

| Input s1 | Input s2 | Output | Reason |
|---|---|---|---|
| `ABCD` | `CDAB` | True | Valid rotation |
| `ABCD` | `ACBD` | False | Not a rotation |
| `""` | `""` | True | Both strings are empty |
| `A` | `A` | True | Same single character |
| `A` | `B` | False | Different characters |
| `ABC` | `ABCD` | False | Different lengths |
| `AAAA` | `AAAA` | True | All characters are identical |

### Important Edge Cases

1. **Empty Strings:** Two empty strings are considered rotations of each other.
2. **Single Character:** A single-character string is a rotation of itself.
3. **Different Lengths:** Strings with different lengths cannot be rotations.
4. **Repeated Characters:** Strings containing repeated characters should also be checked correctly.
5. **Identical Strings:** A string is always a rotation of itself with zero rotations.
**********************************************************************************************************************************************************************************************************
 6. Is There Any Other Way to Solve This Problem?
Yes. We can solve the string rotation problem using different approaches.

### Method 1: Using String Slicing

We can generate different rotations using slicing and compare them with the second string.

```python
def is_rotation(s1, s2):
    if len(s1) != len(s2):
        return False

    for i in range(len(s1)):
        rotated = s1[i:] + s1[:i]

        if rotated == s2:
            return True

    return False


print(is_rotation("ABCD", "CDAB"))
print(is_rotation("ABCD", "ACBD"))
```

**Output:**

```text
True
False
```

**Complexity:**
- Time Complexity: O(n²) in the worst case.
- Space Complexity: O(n) for temporary rotated strings.

### Method 2: Using the find() Method

We can use the `find()` method to locate the second string inside the concatenated first string.

```python
def is_rotation(s1, s2):
    if len(s1) != len(s2):
        return False

    return (s1 + s1).find(s2) != -1


print(is_rotation("ABCD", "CDAB"))
```

**Output:**

```text
True
```
This method also uses the concatenation technique.
**********************************************************************************************************************************************************************************************************
7. Related Interview Questions

### Problem 1: Check Whether Two Strings Are Anagrams

Check whether two strings contain the same characters with the same frequency.

```python
def is_anagram(s1, s2):
    return sorted(s1) == sorted(s2)


print(is_anagram("listen", "silent"))
```

**Output:**

```text
True
```

### Problem 2: Reverse a String

Reverse a given string using slicing.

```python
s = "python"

reverse = s[::-1]

print(reverse)
```

**Output:**

```text
nohtyp
```

### Problem 3: Check Whether a String Is a Palindrome

Check whether a string reads the same forward and backward.

```python
def is_palindrome(s):
    return s == s[::-1]


print(is_palindrome("madam"))
print(is_palindrome("hello"))
```

**Output:**

```text
True
False
```
**********************************************************************************************************************************************************************************************************
 8. Practice Exercise: Return the Number of Rotations Needed

Modify the original function to return the number of left rotations required to convert `s1` into `s2`.

### Python Code

```python
def rotation_count(s1, s2):
    if len(s1) != len(s2):
        return -1

    if not s1:
        return 0

    doubled = s1 + s1
    index = doubled.find(s2)

    if index == -1 or index >= len(s1):
        return -1

    return index


print(rotation_count("ABCD", "CDAB"))
print(rotation_count("ABCD", "BCDA"))
print(rotation_count("ABCD", "ABCD"))
print(rotation_count("ABCD", "ACBD"))
```

**Output:**

```text
2
1
0
-1
```

### Explanation

- `ABCD` to `CDAB` requires 2 left rotations.
- `ABCD` to `BCDA` requires 1 left rotation.
- `ABCD` to `ABCD` requires 0 rotations.
- `ABCD` to `ACBD` is not a rotation, so it returns -1.

 Conclusion:
String rotation is an important string-based problem in Data Structures and Algorithms.
The concatenation technique makes the problem simple and efficient by checking whether the second string exists inside the first string concatenated with itself.
**********************************************************************************************************************************************************************************************************
**********************************************************************************************************************************************************************************************************
