import requests
from PIL import Image

from pokesearch.api import (
    get_ability_data,
    get_ability_effect_entry,
    get_ability_id,
    get_ability_name,
    get_item_category,
    get_item_data,
    get_item_effect_entry,
    get_item_id,
    get_item_name,
    get_item_sprite_url,
    get_poke_abilities,
    get_poke_data,
    get_poke_id,
    get_poke_name,
    get_poke_sprite_url,
    get_poke_types,
    get_spirte_bytes,
)
from pokesearch.layout import build_info, build_info_a, build_info_i, side_by_side
from pokesearch.sprite import ITEM_SPRITE_SIZE, POKE_SPRITE_SIZE, image_to_displayable


def search_p(name: str | None = None, id: int | None = None, width: int = POKE_SPRITE_SIZE) -> str:
    try:
        data: dict = get_poke_data(name, id)

        sprite_url = get_poke_sprite_url(data)
        sprite = ""
        if sprite_url is not None:
            sprite = image_to_displayable(
                get_spirte_bytes(sprite_url),
                width,
                resample=Image.Resampling.BOX,
            )
        info = build_info(
            get_poke_id(data),
            get_poke_name(data),
            get_poke_types(data),
            get_poke_abilities(data),
        )
    except ValueError:
        return "Oh no! Something went wrong, are you sure this Pokemon exists?"
    except requests.HTTPError:
        return "Oh no! Something went wrong, the sprite could not be loaded!"
    except requests.RequestException:
        return "Oh no! Something went wrong, make sure to have an internet connection!"
    except TypeError:
        return "Oh no! Something went wrong, API gave something I can't work with!"
    except Exception:
        return "Oh no! Something went wrong!"

    return side_by_side(sprite, info, width)


def search_i(name: str | None = None, id: int | None = None, width: int = ITEM_SPRITE_SIZE) -> str:
    try:
        data: dict = get_item_data(name, id)

        sprite_url = get_item_sprite_url(data)
        sprite = ""
        if sprite_url is not None:
            sprite = image_to_displayable(
                get_spirte_bytes(sprite_url),
                width,
                crop=False,
                resample=Image.Resampling.NEAREST,
            )
        info = build_info_i(
            get_item_id(data),
            get_item_name(data),
            get_item_category(data),
            get_item_effect_entry(data),
        )
    except ValueError:
        return "Oh no! Something went wrong, are you sure this Item exists?"
    except requests.HTTPError:
        return "Oh no! Something went wrong, the sprite could not be loaded!"
    except requests.RequestException:
        return "Oh no! Something went wrong, make sure to have an internet connection!"
    except TypeError:
        return "Oh no! Something went wrong, API gave something I can't work with!"
    except Exception:
        return "Oh no! Something went wrong!"

    return side_by_side(sprite, info, width)


def search_a(name: str | None = None, id: int | None = None) -> str:
    try:
        data: dict = get_ability_data(name, id)

        info = build_info_a(
            get_ability_id(data),
            get_ability_name(data),
            get_ability_effect_entry(data),
        )
    except ValueError:
        return "Oh no! Something went wrong, are you sure this Ability exists?"
    except requests.RequestException:
        return "Oh no! Something went wrong, make sure to have an internet connection!"
    except TypeError:
        return "Oh no! Something went wrong, API gave something I can't work with!"
    except Exception:
        return "Oh no! Something went wrong!"

    return "\n".join(info)
