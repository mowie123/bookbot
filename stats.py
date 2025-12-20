import sys
def get_num_words(book):
    book = get_book_text(book)
    words = len(book.split())
    return (f"Found {words} total words")

def get_book_text(file_path):
    with open(file_path) as f:
        file = f.read()
    return file

def get_num_letters(book):
    book = get_book_text(book)
    letters = {}
    for letter in book.lower():
        if letter.isalpha():
            if letter in letters:
                letters[letter] += 1
            else:
                letters[letter] = 1
    return letters

def sort_on(letters):
    return letters[1]   

def sort_letters(book):
    letters = get_num_letters(book)
    sorted_letters = {}
    sorted_letters = sorted(letters.items(), key=sort_on, reverse=True)
    return sorted_letters

def report(book):
    book = book
    words = get_num_words(book)
    sorted_letters = sort_letters(book)
    print ("============ BOOKBOT ============")
    print (f"Analyzing book found at {book}")
    print ("----------- Word Count ----------")
    print (words)
    print ("--------- Character Count -------")
    for letter in sorted_letters:
        print (f"{letter[0]}: {letter[1]}")
    print ("============= END ===============")

def get_book(file_path):
    with open(file_path) as f:
        file = f.read()
    return file

def run():
    if len(sys.argv) != 2:
        print ("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        report(sys.argv[1])
