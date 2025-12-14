import sys
from sys import argv

from stats import count_letters, count_words, sort_letter_stats


def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()


def main():
    if len(sys.argv) <= 1:
        print("Please provide a file path.")
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        text = get_book_text(sys.argv[1])
        word_count = count_words(text)
        letter_stats = count_letters(text)
        sorted_letter_stats = sort_letter_stats(letter_stats)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {sys.argv[1]}...")
        print("----------- Word Count ----------")
        print(f"Found {word_count} total words")
        print("--------- Character Count -------")
        for letter, count in sorted_letter_stats:
            if letter.isalpha():
                print(f"{letter}: {count}")

        print("============= END ===============")


main()
