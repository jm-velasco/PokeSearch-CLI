from typing import Any

import requests
from requests.models import Response

POKEAPI: str = "https://pokeapi.co/api/v2/"
POKECATEGORY = "pokemon/"
ITEMCATEGORY = "item/"
ABILITIESCATEGORY = "ability/"

def get_request(url:str) -> Response:
    return requests.get(url)

def get_ability_data(name:str|None=None, id:int|None=None) ->dict:
    url: str = POKEAPI + ABILITIESCATEGORY

    if name is not None:
        url += name
    elif id is not None:
        url += str(id)

    re:Response = get_request(url)

    #check if request was succesful
    http_status:int = re.status_code
    if http_status != 200:
        raise ValueError("Ability not found!")

    #check if its a dict
    data = re.json()
    if not isinstance(data, dict):
        raise TypeError("Returned Object not dict!")
    return data

def get_ability_id(data:dict[str, Any]) -> int:
    return data["id"]


def get_ability_name(data:dict[str, Any]) -> str:
    return data["name"]


def get_ability_effect_entry(data:dict[str, Any]) -> str:
    for entry in data["effect_entries"]:
        if entry["language"]["name"] == "en":
            return entry["short_effect"]
    return "no entry found"


def get_item_data(name:str|None=None, id:int|None=None) ->dict:
    url: str = POKEAPI + ITEMCATEGORY

    if name is not None:
        url += name
    elif id is not None:
        url += str(id)

    re:Response = get_request(url)

    #check if request was succesful
    http_status:int = re.status_code
    if http_status != 200:
        raise ValueError("Item not found!")

    #check if its a dict
    data = re.json()
    if not isinstance(data, dict):
        raise TypeError("Returned Object not dict!")
    return data
    

def get_item_category(data:dict[str, Any]):
    return data["category"]["name"]

def get_item_effect_entry(data:dict[str, Any]) -> str:
    for entry in data["effect_entries"]:
        if entry["language"]["name"] == "en":
            return entry["short_effect"]
    return "no entry found"


def get_item_id(data:dict[str, Any]) -> int:
    return data["id"]
    

def get_item_name(data:dict[str, Any]) -> str:
    return data["name"]


def get_item_sprite_url(data:dict[str, Any]) -> str | None:
    return data["sprites"]["default"]
    

def get_poke_data(name:str|None=None, id:int|None=None) -> dict:
    #check for what argument was given
    url:str = POKEAPI + POKECATEGORY
    
    if name is not None:
        url += name
    elif id is not None:
        url += str(id)

    re:Response = get_request(url)

    #check if request was succesful
    http_status:int = re.status_code
    if http_status != 200:
        raise ValueError("Pokemon not found!")

    #check if its a dict
    data = re.json()
    if not isinstance(data, dict):
        raise TypeError("Returned Object not dict!")
    return data


def get_poke_id(data:dict[str, Any]) -> int:
    return data["id"]


def get_poke_name(data:dict[str, Any]) -> str:
    return data["name"]


def get_poke_types(data:dict[str, Any]) -> list[str]:
    types = data["types"]
    type_list = []

    for type in types:
        type_list.append(type["type"]["name"])

    return type_list

def get_poke_sprite_url(data:dict[str, Any]) -> str | None:
    sprite = data["sprites"]["front_default"]
    if sprite is None:
        sprite = data["sprites"]["other"]["official-artwork"]["front_default"]
    return sprite

def get_poke_abilities(data:dict[str, Any]) -> list[str]:
    abilities = data["abilities"]
    ability_list = []

    for ability in abilities:
        ability_list.append(ability["ability"]["name"])

    return ability_list


def get_spirte_bytes(url:str) -> bytes:
    re:Response = get_request(url)

    #check if request was succesful
    http_status:int = re.status_code
    if http_status != 200:
        raise requests.HTTPError("Sprite could not be loaded!")

    return re.content
