def count_words(text):
    words = text.split()
    return len(words)


def count_letters(text):
    letters = {}
    for char in text.lower():
        if char.isalpha():
            letters[char] = letters.get(char, 0) + 1
    return letters


def sort_letter_stats(letter_stats):
    sorted_stats = sorted(letter_stats.items(), reverse=True, key=lambda x: x[1])
    return sorted_stats
