# PokeSearch CLI

A Python command-line tool that looks up Pokémon, items and abilities via the [PokeAPI](https://pokeapi.co/) and renders sprites as colored half-block art right in your terminal.

## What it can do

- **Pokémon Search** -> shows sprite, number, name, types and abilities 
- **Items Search** -> shows sprite, number, name, category and short effect
- **Abilities Search** -> shows number, name and short effect

Search by name (`pikachu`, `master-ball`) or by ID (`25`).
If there is no sprite, it is skipped. If there is no English effect text, it shows `no entry found`.

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- A terminal with 24-bit color support for the sprites
- An internet connection

Tested on Zed and VSC.

## Installation

```bash
git clone https://github.com/jm-velasco/PokeSearch-CLI.git
cd PokeSearch-CLI
uv sync
```

## How to run
In the project root run:
```bash
uv run pokesearch
```

Pick what you want to search for: Pokémon, Abilities or Items.
Now you can search via Name or ID.
Names use the English PokeAPI spelling, with hyphens instead of spaces (`mr-mime`, `choice-band`). Upper or lower case doesn't matter.

## Running the tests

```bash
uv run pytest
```

The tests call the real PokeAPI, so they need an internet connection.

## Credits

Data and sprites come from [PokeAPI](https://pokeapi.co/).
Pokémon and all related names are trademarks of Nintendo, Game Freak and The Pokémon Company.
This is a non-commercial hobby project.
