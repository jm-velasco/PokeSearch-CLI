from pathlib import Path

import questionary
from PIL import Image

from pokesearch.search import search_a, search_i, search_p
from pokesearch.sprite import POKE_SPRITE_SIZE, image_to_displayable

RESOURCES: Path = Path(__file__).parent / "resources"


def cli_img() -> str:
    pika_bytes = (RESOURCES / "pikachu.png").read_bytes()
    return image_to_displayable(pika_bytes, POKE_SPRITE_SIZE, resample=Image.Resampling.BOX)


def item_search():
    while True:

        input_string = questionary.text("What Item are you searching").ask()
        input_string = input_string.lower()
        input_int = input_to_int_maybe(input_string)
        questionary.print("──────────────────────────────────────────────────────────────────────────────")
        if  input_int == -1:
            print(search_i(input_string))
        else:
            print(search_i(id=input_int))
        questionary.print("──────────────────────────────────────────────────────────────────────────────")
        choice = questionary.select(
            "What's next on your mind?",
            choices=[
                "Search again",
                "Quit",
                "Go to Main menu",
            ],
        ).ask()
        
        if choice == "Quit":
            return
        elif choice == "Go to Main menu":
            wants_main = True
            break
        
    if wants_main:
        main()

def ability_search():
    while True:

        input_string = questionary.text("What Ability are you searching").ask()
        input_string = input_string.lower()
        input_int = input_to_int_maybe(input_string)
        questionary.print("──────────────────────────────────────────────────────────────────────────────")
        if  input_int == -1:
            print(search_a(input_string))
        else:
            print(search_a(id=input_int))
        questionary.print("──────────────────────────────────────────────────────────────────────────────")
        choice = questionary.select(
            "What's next on your mind?",
            choices=[
                "Search again",
                "Quit",
                "Go to Main menu",
            ],
        ).ask()
        
        if choice == "Quit":
            return
        elif choice == "Go to Main menu":
            wants_main = True
            break
    
    if wants_main:
            main()

def poke_search():
    while True:

        input_string = questionary.text("What are Pokemon are you searching").ask()
        input_string = input_string.lower()
        input_int = input_to_int_maybe(input_string)
        questionary.print("──────────────────────────────────────────────────────────────────────────────")
        if  input_int == -1:
            print(search_p(input_string))
        else:
            print(search_p(id=input_int))
        questionary.print("──────────────────────────────────────────────────────────────────────────────")
        choice = questionary.select(
            "What's next on your mind?",
            choices=[
                "Search again",
                "Quit",
                "Go to Main menu",
            ],
        ).ask()

        if choice == "Quit":
            return
        elif choice == "Go to Main menu":
            wants_main = True
            break
        
    if wants_main:
        main()
    

def input_to_int_maybe(input:str):
    try:
        input_int = int(input)
        return input_int
    except ValueError:
        return -1

def main() -> int:
    
    questionary.print("Welcome to PokeSerach CLI! ✨")
    print(cli_img())

    choice = questionary.select(
        "What are you searching?",
        choices=[
            "Pokemon",
            "Abilities",
            "Items",
            "Quit",
        ],
    ).ask()

    if choice == "Pokemon":
        poke_search()
    elif choice == "Abilities":
        ability_search()
    elif choice == "Items":
        item_search()
    elif choice == "Quit":
        return 0
    return 0