from words import words
import random
letter = input("enter char: ")
def init_state(secret: str, max_tries: int) -> dict:
    display = "_" * len(secret)
    guessed ={letter}
    wrong_guessed = 0
    return {
        "secret":secret,               #המילה הסודית
        "display": display,       #רשימת תוים לתצוגה "_"
        "guessed": guessed,        #אותיות שנוחשו
        "worng_guessed": wrong_guessed,       #כמה טעויות בוצעו
        "max_tries": max_tries,           #מגבלה
    }
geuss_word = random.choice(words)
start_game = init_state(geuss_word, 6)


def validate_guess(ch: str, guessed: set[str]) -> tuple[bool, str]:
#        בודק תקינות אות יחידה, אם לא נוחשה קודם, ומחזיר הודעת תקין או שגיאה ומעדכן את המשחק
    for i in start_game:
        if ["guessed"] == len(["secret"]):
            return True
        else:
            return False
correct_ch = validate_guess(letter,start_game["guessed"])


def apply_guess(state: dict, ch: str) -> bool:
    # מחזיר אמת אם נחישנו אפילו אות אחת אחרת False
    for ch in state:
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