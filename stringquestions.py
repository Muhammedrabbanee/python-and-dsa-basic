# Count Characters

def count_characters(text):
    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    return counts
print(count_characters("hello"))

#  Check Anagram

def is_anagram(str1, str2):
    if len(str1) != len(str2):
        return False
    return count_characters(str1) == count_characters(str2)
print(is_anagram("listen","silent"))

# Longest word

def longest_word(text):
    words = text.split()
    longest = ''
    for w in words:
        if len(W) > len(longest):
            longest = w
    return longest
print(len("phyton is awesome"))

# count vowels and consonants

def count_vowels_consonants(text):
    vowels = set('aeiouAEIOU')
    v = c = 0
    for ch in text:
        if ch.isalpha():
            if ch in vowels: v +=1
            else: c += 1
    return(v,c)
print(count_vowels_consonants("Hello world"))

# Remove spaces

def remove_spaces(text):
    result = '' 
    for ch in text:
        if ch != ' ':
            result += ch
    return result
print(remove_spaces("karakara karthi"))



