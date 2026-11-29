from pokesearch.api import get_poke_data,get_spirte_bytes, get_poke_name, get_poke_abilities, get_poke_types, get_poke_sprite_url
from pokesearch.sprite import image_to_displayable


def search(name:str|None=None, id:int|None=None) -> str:
    output_list:list[str] = []
    data:dict = get_poke_data(name, id)

    output_list.append(image_to_displayable(get_spirte_bytes(get_poke_sprite_url(data))))

    output_list.append(f"Name:{get_poke_name(data)}")

    output_list.append(f"Type(s): {", ".join(get_poke_types(data))}")

    abilities:list[str] = get_poke_abilities(data)
    abi_str = ""
    for i in range(0, len(abilities)):
        abi_str += f"{i + 1}. {abilities[i]} "
    output_list.append(f"Abilities: {abi_str}")

    return "\n".join(output_list)
    