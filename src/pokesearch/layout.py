from itertools import zip_longest

LABEL_WIDTH: int = 11
GAP: str = "  │  "


def build_info_a(ability_id: int, name: str, entry: str) -> list[str]:
    lines = [f"#{ability_id}  {name.capitalize()}", ""]
    lines.append(f"{'Entry':<{LABEL_WIDTH}}{entry}")
    lines.append("")
    return lines


def build_info_i(item_id: int, name: str, category:str, entry:str) -> list[str]:
    lines = [f"#{item_id}  {name.capitalize()}", ""]
    lines.append(f"{'Category':<{LABEL_WIDTH}}{category}")
    lines.append(f"{'Entry':<{LABEL_WIDTH}}{entry}")
    lines.append("")
    return lines


def build_info(poke_id: int, name: str, types: list[str], abilities: list[str]) -> list[str]:
    lines = [f"#{poke_id}  {name.capitalize()}", ""]
    lines.append(f"{'Type':<{LABEL_WIDTH}}{', '.join(types)}")
    lines.append("")

    for i, ability in enumerate(abilities):
        label = "Abilities" if i == 0 else ""
        lines.append(f"{label:<{LABEL_WIDTH}}{i + 1}. {ability}")

    return lines


def side_by_side(sprite: str, info: list[str], width: int) -> str:
    sprite_lines = sprite.split("\n")
    rows = zip_longest(sprite_lines, info, fillvalue="")

    out = []
    for left, right in rows:
        left = left or " " * width
        out.append(f"{left}{GAP}{right}")

    return "\n".join(out)
