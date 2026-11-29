from pokesearch.api import get_poke_data, get_poke_name, get_poke_types, get_poke_sprite_url


def test_get_ditto_data():
    data:dict = get_poke_data("ditto")
    
    assert data["id"] == 132
    assert data["name"] == "ditto"
    assert [t["type"]["name"] for t in data["types"]] == ["normal"]

def test_get_id_data():
    data:dict = get_poke_data(None, 12)
    assert data["id"] == 12
    assert data["name"] == "butterfree"
    assert [t["type"]["name"] for t in data["types"]] == ["bug", "flying"]

def test_get_with_name_and_id():
    #should ignore the id
    data:dict = get_poke_data("ditto", 12)
    
    assert data["id"] == 132
    assert data["name"] == "ditto"
    assert [t["type"]["name"] for t in data["types"]] == ["normal"]

def test_get_name():
    name = get_poke_name(get_poke_data("ditto"))

    assert name == "ditto"

def test_get_types():
    type_list = get_poke_types(get_poke_data("ditto"))

    assert type_list == ["normal"]

def test_get_types2():
    type_list = get_poke_types(get_poke_data(None, 12))

    assert type_list == ["bug", "flying"]


def test_get_sprites_url():
    url = get_poke_sprite_url(get_poke_data("ditto"))

    assert url == "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/132.png"
    