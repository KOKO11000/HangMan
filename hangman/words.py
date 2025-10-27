import random

words = ["banana", "apple","avocado","cherris","bluebarries","kiwi","apricot","cantaloupe","mango" ]

def choose_secret_word(words: list[str]) -> str:
    return words[random]
print(choose_secret_word(words)) 