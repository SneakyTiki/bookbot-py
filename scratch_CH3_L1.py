# test file for trying code
# BookBot - CH3 - Lesson 1

# THE ASSIGNMENT
# Construct a list of dictionaries
# Each dictionary should have a key of 'char' and a value of 'num'
# The list of dictionaries should be sorted by descending frequency (recommend using sort())
# Non-letter characters should be stripped using the .isalpha() function

# THE PLAN
# 1) Find a way to split the existing dictionary into multiples
# 2) Use sort() to change the sorting
# 3) Use .isalpha() if statement to decide whether key-value pair is displayed in the report
# 4) Format the report

# let's import the working function
from stats import char_count

test_string = "Just some garbage to practice with ! @ # 1 2 3"

print(char_count(test_string))

def sorting_definition(dictionary):
    # function to define sorting order
    # input is dictionary
    # output is value for key="num"
    # look-up lamba functions in python for another way to do this
    return dictionary["num"]

original_dictionary = char_count(test_string)
display_list = []
for dic_pair in original_dictionary:    #iterate through each key in dictionary
    if dic_pair.isalpha() == True:      #check if key is alphabet character
        print(dic_pair)     #print key
        print(original_dictionary[dic_pair])    #print value for key
        temp_dic = {}   #temporary dictonary to store the key-value pair
        #temp_dic[dic_pair] = original_dictionary[dic_pair]  #add the key-value pair to the temp dictionary
        temp_dic["char"] = dic_pair     #whoops, what the lesson actually asked for
        temp_dic["num"] = original_dictionary[dic_pair]     #whoops, what the lesson actually asked for
        print(temp_dic)     #print the temporary dictionaries
        display_list.append(temp_dic)   #add each dictionary to the display list

display_list.sort(key = sorting_definition, reverse=True)   #sort in descending order of appearances

for i in range(0,len(display_list)):
    print(display_list[i])     # print each item on its own line
    print(f"{display_list[i]["char"]}: {display_list[i]["num"]}")   #print how assignment wants


#for i in range(0,len(display_list)):
#    print(display_list[i]["num"])       #holy shit, that works (index into list, then pull key-value)
   
