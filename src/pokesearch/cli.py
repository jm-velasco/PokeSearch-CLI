from pathlib import Path
from questionary import Style
import questionary
from pokesearch.search import search
from pokesearch.sprite import image_to_displayable

RESOURCES: Path = Path(__file__).parent / "resources"


def cli_img() -> str:
    cat_bytes = (RESOURCES / "Pika.png").read_bytes()
    return image_to_displayable(cat_bytes, 20)


def poke_search():
    while True:

        input_string = questionary.text("What are Pokemon are u searching").ask()
        input_string = input_string.lower()
        input_int = input_to_int_maybe(input_string)
        questionary.print("──────────────────────────────────────────────────────────────────────────────")
        if  input_int == -1:
            print(search(input_string))
        else:
            print(search(id=input_int))
        questionary.print("──────────────────────────────────────────────────────────────────────────────")
        choice = questionary.select(
            "Search again or Quit",
            choices=[
                "Search",
                "Quit",
            ],
        ).ask()

        if choice == "Quit":
            return
    

def input_to_int_maybe(input:str):
    try:
        input_int = int(input)
        return input_int
    except ValueError:
        return -1

def main() -> int:
    
    questionary.print("Welcome to PokeSerach CLI! ✨", "bold fg:#00875f bg:#c0c0c0")
    print(cli_img())

    choice = questionary.select(
        "What are u searching?",
        choices=[
            "Pokemon",
            "Abilities",
            "Items"
        ],
        style=Style([
            ("qmark", "fg:#00875f bold"),
            ("question", "bold fg:#00875f bg:#c0c0c0"),
            ("pointer", "fg:#00875f bold"),
            ("highlighted", "bold fg:#00875f bg:#c0c0c0"),
            ("selected", "fg:#00875f"),
            ("answer", "fg:#00875f bold"),
        ])
    ).ask()

    if choice == "Pokemon":
        poke_search()
    return 0