from stats import num_of_words, letter_count, sorted_letter_count
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = num_of_words(book_text)
    
    #print(letter_count(book_text))
    counts = letter_count(book_text)
    sorted_counts = sorted_letter_count(counts)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in sorted_counts:
        print(item["char"] + ": " + str(item["num"]))
    print("============= END ===============")

def get_book_text(book_path):
    with open(book_path) as book:
        return book.read()
    



main()
