def reverse_words(sentence):
    words = sentence.split()
    return " ".join(reversed(words))

def count_vowels(text):
    return sum(1 for c in text.lower() if c in "aeiou")

def truncate(text, max_len):
    if len(text) > max_len:
        return text[:max_len] + "..."
    return text
