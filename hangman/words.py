import random

words = ["banana", "apple","avocado","cherris","bluebarries","kiwi","apricot","cantaloupe","mango" ]

def choose_secret_word(words: list[str]) -> str:
    rand = random.randint(0, len(words))
    return words[rand]
print(choose_secret_word(words)) 
