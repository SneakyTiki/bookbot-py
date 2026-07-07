# functions for analyzing text

def word_count(book_text):
    # takes string as input
    # returns integer representing number of words in the string

    # turn string into list
    word_list = book_text.split()

    # return integer of items in list
    return len(word_list)

def char_count(book_text):
    # takes string as input
    # returns dictionary
    #   key= each unique character in text
    #   value= integer count of times that character appeared in the string

    # convert text to lower case
    text_lowercase = book_text.lower()

    # generate set of unique characters in the text
    unique_chars = set()
    for char in text_lowercase:
        unique_chars.add(char)

    # generate sorted tuple of unique characters
    sorted_unique_chars = sorted(unique_chars)

    # generate a dictionary for tracking character count
    count_dictionary = {}
    for char in sorted_unique_chars:
        count_dictionary[char] = 0

    # parse the lowercase text again to count the characters and increment dictionary values
    for char in text_lowercase:
        count_dictionary[char] += 1

    return count_dictionary

def sorting_definition(dictionary):
    # function to define sorting order
    # input is dictionary
    # output is value for key="num"
    # look-up lambda functions in python for another way to do this
    return dictionary["num"]

def pretty_formatting(char_count_dictionary):
    # function to format result per assignment
    # takes dictionary as input (formatted as in char_count)
    # returns LIST of dictionaries with keys= "char", "num"

    display_list = []
    for dic_pair in char_count_dictionary:    #iterate through each key in dictionary
        if dic_pair.isalpha() == True:      #check if key is alphabet character
            temp_dic = {}   #temporary dictonary to store the key-value pair
            temp_dic["char"] = dic_pair     #lesson-defined key "char"
            temp_dic["num"] = char_count_dictionary[dic_pair]     #lesson-defined key "num"
            display_list.append(temp_dic)   #add each dictionary to the display list

    display_list.sort(key = sorting_definition, reverse=True)   #sort in descending order of char_count

    return display_list

#    for i in range(0,len(display_list)):
#        print(f"{display_list[i]["char"]}: {display_list[i]["num"]}")   #print how assignment wants