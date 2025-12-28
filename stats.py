def num_of_words(book_text):
    words = book_text.split()
    return len(words) 

def letter_count(book_text):
    char_counts = {}
    for char in book_text.lower():
        if char.isalpha():
            if char in char_counts:
                char_counts[char] += 1
            else:
                char_counts[char] = 1
    return char_counts

def sort_on(item):
    return item["num"]

def sorted_letter_count(letter_counts):
    list_of_dicts = []
    for letter in letter_counts:
        list_of_dicts.append({"char": letter, "num": letter_counts[letter]})
    list_of_dicts.sort(reverse=True, key=sort_on)
    return list_of_dicts