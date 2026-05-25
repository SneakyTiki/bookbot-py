# test file for trying code
# BookBot - CH2 - Lesson 6

# THE PLAN
# 1) convert the text to lowercase, per the assignment
# 2) parse the text to pull all unique characters into a set()
# 3) move the set into a Tuple (because I don't know if the set can change order while being operated on)
    # 3a) consider using sorted() to make it clean and alphabetical
# 4) use the list of unique characters to parse the text again, increment count of each character in a dictionary
    # 4a) I think this will be a combo of a for loop and if statement

string = "This is some text I need to parse"
print(string)

def main():
    # convert text to lower case
    text_lowercase = string.lower()
    print(text_lowercase)

    # generate set of unique characters in the text
    unique_chars = set()
    for char in text_lowercase:
        unique_chars.add(char)
    print(unique_chars)

    # generate sorted tuple of unique characters
    sorted_unique_chars = sorted(unique_chars)
    print(sorted_unique_chars)

    # generate a dictionary for tracking character count
    count_dictionary = {}
    for char in sorted_unique_chars:
        count_dictionary[char] = 0

    print(count_dictionary)

    # parse the lowercase text again to count the characters and increment dictionary values
    for char in text_lowercase:
        count_dictionary[char] += 1

    print(count_dictionary)

main()
