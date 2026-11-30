from pokesearch.api import (
    get_item_data,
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
from pokesearch.layout import build_info, build_info_i, side_by_side
from pokesearch.sprite import SPRITE_WIDTH, image_to_displayable


def search_p(name: str | None = None, id: int | None = None, width: int = SPRITE_WIDTH) -> str:
    data: dict = get_poke_data(name, id)

    sprite = image_to_displayable(get_spirte_bytes(get_poke_sprite_url(data)), width)
    info = build_info(
        get_poke_id(data),
        get_poke_name(data),
        get_poke_types(data),
        get_poke_abilities(data),
    )

    return side_by_side(sprite, info, width)


def search_i(name: str | None = None, id: int | None = None, width: int = SPRITE_WIDTH) -> str:
    data: dict = get_item_data(name, id)

    sprite = image_to_displayable(get_spirte_bytes(get_item_sprite_url(data)), width)
    info = build_info_i(
        get_item_id(data),
        get_item_name(data),
    )

    return side_by_side(sprite, info, width)
