from words import words
from words import choose_secret_word
import random

secret = choose_secret_word(words)
display = "_" * len(secret)
guessed = {}
wrong_guessed = 0

 
def init_state(secret: str, max_tries: int) -> dict:
    global display, guessed, wrong_guessed
    return {
        "secret":secret,               #המילה הסודית
        "display": display,       #רשימת תוים לתצוגה "_"
        "guessed": guessed,        #אותיות שנוחשו
        "worng_guessed": wrong_guessed,       #כמה טעויות בוצעו
        "max_tries": max_tries,           #מגבלה
    }
guess_word = random.choice(words) 
start_game = init_state(guess_word, 6)



def validate_guess(ch: str, guessed: set[str]) -> tuple[bool, str]:
#        בודק תקינות אות יחידה, אם לא נוחשה קודם, ומחזיר הודעת תקין או שגיאה ומעדכן את המשחק   
    for i in start_game:
        if ["guessed"] == len(["secret"]):
            return True
        else:
            return False
letter = input("enter char: ")
correct_ch = validate_guess(letter,start_game["guessed"])


def apply_guess(state: dict, ch: str) -> bool:
    # מחזיר אמת אם נחישנו אפילו אות אחת אחרת False 
        if ch == state["secret"]:
            return True
        else:
            return False
is_in_secret = apply_guess(start_game, letter)

def is_won(state: dict) -> bool:
    # אם כל האותיות נחשפו מחזיר True
    if apply_guess == init_state(["secret"]):
        return True 
    pass


def is_lost(state: dict) -> bool:
    # if Worng_guesses >= max_tries return True
    worng_guess = 0
    max_tries = 10
    if worng_guess >= max_tries:
        return True
    pass

def render_display(state: dict) -> str:
    # מחרוזת תצוגה כמו _ _ נ _ ה


    pass

def render_summary(state: dict) -> str:
    # סיכום סופי: המילה הסודית + כל האותיות שנוחשו
    pass