#Learning to use the 'sys' module to accept commandline arguments with my program

#import the sys module
import sys

#Your last two points are exactly right. sys.argv is just a list of strings - what you do with them is entirely up to you.

#Boots interaction
#sys is a built-in module, not a function. A module is essentially a file full of variables, functions, and other objects that you can import and use.
#Your description of sys.argv is mostly right, but the splitting on spaces is actually done by the shell (your terminal), not Python. Python just receives the already-split list. This distinction matters because if you want to pass an argument that contains a space, you wrap it in quotes: python3 main.py "my book.txt" - the shell sees the quotes and treats it as one argument.
#The -c and -m flags are consumed by the Python interpreter itself before your script even runs, so they don't appear in sys.argv the way regular arguments do. That's a reasonable thing to be curious about but not something you need to worry about for this lesson.


print(sys.argv)
#The output of this is essentially whatever the user put in the terminal
#So:
#python3 scratch_CH3_L2.py this junk should populate the sysargv list
#Returned:
#['scratch_CH3_L2.py', 'this', 'junk', 'should', 'populate', 'the', 'sysargv', 'list']

#IMPORTANT
#index 0 is always the file being executed.
#Input:
#python3 testing scratch_CH3_L2.py
#Output:
#python3: can't open file '/home/tiki/code/tiki/bookbot/testing': [Errno 2] No such file or directory