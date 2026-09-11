# import necessary functions and variable from other files

# from file stats.py, import function word_count
from stats import word_count, char_count, pretty_formatting

# built-in sys module for accessing commandline arguments
import sys

# Check for correct commandline argument syntax
# I now realize that checking for path_to_file being a string is stupid and redundant
# Since sys.argv is always a list of strings
#if len(sys.argv) == 1:
    #print(f"Whoops! You didn't specify a location for the text being analyzed.")
    #print(f"Usage: python3 main.py <path_to_book>")
    #sys.exit(1)
#elif len(sys.argv) > 2:
    #print(f"Just letting you know, this program only accepts 1 argument: The filepath.")
    #print(f"Usage: python3 main.py <path_to_book>")

def get_book_text(path_to_file="books/frankenstein.txt"):
    # input is string= a filepath
    # output is string= contents of file
    book_text = ""

    # check validity of input. Seems slightly more useful than
    # OSError: [Errno 9] Bad file descriptor
    if type(path_to_file) != str:
        print(f"Oops! {path_to_file} is not a valid file path. It must be a string.")
        return
    
    with open(path_to_file) as file:
        book_text = file.read()
    return book_text
    
def main(file_path):
    # call functions to pull the text from the file and do what lesson wants
    # input is string= a filepath
    # output is determined by current lesson

    file_path = "books/frankenstein.txt" #sys.argv[1]
    text = get_book_text(file_path)
    num_words = word_count(text)
    character_counts = char_count(text)
    formatted_character_count = pretty_formatting(character_counts)
    
    # format output for assignment
    print(f"============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print(f"----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print(f"--------- Character Count -------")
    # display result line-by-line per assignment
    for i in range(0,len(formatted_character_count)):
        print(f"('{formatted_character_count[i]["char"]}', {formatted_character_count[i]["num"]})")
    print(f"============= END ===============")

# call main function
main("books/frankenstein.txt")