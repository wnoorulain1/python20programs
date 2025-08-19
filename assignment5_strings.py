# Assignment 5 - String Solutions

# Q1. Calculate the length of a string
def string_length(s):
    return len(s)


# Q2. Count character frequency in a string
def char_frequency(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq


# Q3. Get string made of first 2 and last 2 chars
def first_last_2(s):
    return s[:2] + s[-2:] if len(s) >= 2 else ""


# Q4. Replace all occurrences of first char with '$' except the first itself
def replace_char(s):
    return s[0] + s[1:].replace(s[0], '$') if s else ""


# Q5. Swap first two chars of two strings and join with space
def swap_strings(a, b):
    return b[:2] + a[2:] + " " + a[:2] + b[2:]


# Q6. Add 'ing' or 'ly'
def add_ing(s):
    if len(s) < 3:
        return s
    return s + "ly" if s.endswith("ing") else s + "ing"


# Q7. Replace 'not'...'poor' with 'good'
def not_poor(s):
    not_index = s.find("not")
    poor_index = s.find("poor")
    if not_index != -1 and poor_index != -1 and poor_index > not_index:
        return s[:not_index] + "good" + s[poor_index+4:]
    return s


# Q8. Find longest word in a list
def longest_word(words):
    return max(words, key=len)


# Q9. Remove nth index char
def remove_nth(s, n):
    return s[:n] + s[n+1:]


# Q10. Unique sorted words
def unique_sorted_words(s):
    words = s.split(",")
    return ",".join(sorted(set(w.strip() for w in words)))


# Q11. Reverse string if length multiple of 4
def reverse_if_multiple_of_4(s):
    return s[::-1] if len(s) % 4 == 0 else s


# Q12. Uppercase if 2 of first 4 chars are uppercase
def uppercase_condition(s):
    return s.upper() if sum(1 for c in s[:4] if c.isupper()) >= 2 else s


# Q13. Check if string starts with specified chars
def starts_with(s, prefix):
    return s.startswith(prefix)


# Q14. Print float upto 2 decimal places
def format_float(n):
    return f"{n:.2f}"


# Q15. Count repeated characters
def repeated_chars(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return {ch: count for ch, count in freq.items() if count > 1}


# Q16. Print index of each char
def char_indices(s):
    return {ch: i for i, ch in enumerate(s)}


# Q17. Convert string to list
def string_to_list(s):
    return list(s)


# Q18. Swap comma and dot
def swap_comma_dot(s):
    return s.replace(",", "temp").replace(".", ",").replace("temp", ".")


# Q19. Find smallest and largest word
def smallest_largest(s):
    words = s.split()
    return min(words, key=len), max(words, key=len)


# Q20. Remove consecutive duplicates
def remove_consecutive_duplicates(s):
    result = s[0] if s else ""
    for ch in s[1:]:
        if ch != result[-1]:
            result += ch
    return result


# Example runs (can be removed before posting to Git)
if __name__ == "__main__":
    print("Q1:", string_length("hello"))
    print("Q2:", char_frequency("google.com"))
    print("Q3:", first_last_2("thisisniceone"))
    print("Q4:", replace_char("restart"))
    print("Q5:", swap_strings("abc", "xyz"))
    print("Q6:", add_ing("string"))
    print("Q7:", not_poor("The lyrics is not that poor!"))
    print("Q8:", longest_word(["one", "three", "seventeen"]))
    print("Q9:", remove_nth("python", 2))
    print("Q10:", unique_sorted_words("red, white, black, red, green, black"))
    print("Q11:", reverse_if_multiple_of_4("abcd"))
    print("Q12:", uppercase_condition("ABcdhello"))
    print("Q13:", starts_with("hello", "he"))
    print("Q14:", format_float(3.1415926))
    print("Q15:", repeated_chars("thequickbrownfoxjumpsoverthelazydog"))
    print("Q16:", char_indices("python"))
    print("Q17:", string_to_list("python"))
    print("Q18:", swap_comma_dot("32.054,23"))
    print("Q19:", smallest_largest("This is a test string"))
    print("Q20:", remove_consecutive_duplicates("aaabbbccaaddd"))
