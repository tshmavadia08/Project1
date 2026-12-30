# string concatenation (how to put strings together)
# suppose we want to create a string that says "subscribe to ____"
youtuber = "Shashank" #some string variable

# a few ways to do this
# this all works same 
# print("subscribe to " + youtuber)
# print("subscribe to {}".format(youtuber))
# print(f"subscribe to {youtuber}")

# adj = input("Adjective: ")
# verb1 = input("Verb: ")
# verb2 = input("Verb: ")
# celebrity = input("Celebrity: ")
# madlib = f"Computer Language is so {adj}. It makes me so excited all the time because \
# I love {verb1}. Stay tunned for more {verb2}. As you are a famous {celebrity}, \
# you should subscribe to my channel."

# print(madlib)

from sample_madlibs import new, airplane, zombies, mylove
import random

if __name__ == '__main__':
    madlibs = [new, airplane, zombies, mylove]
    madlib = random.choice(madlibs)
    print(madlib)