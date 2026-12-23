from pokesearch.search import search_a, search_i, search_p


def test_search_pokemon():
    result = search_p("ditto")

    assert "#132  Ditto" in result
    assert "normal" in result
    assert "limber" in result

def test_search_pokemon_id():
    result = search_p(id=12)

    assert "#12  Butterfree" in result
    assert "bug, flying" in result

def test_search_pokemon_not_found():
    result = search_p("missingno")

    assert result == "Oh no! Something went wrong, are you sure this Pokemon exists?"

def test_search_item():
    result = search_i("potion")

    assert "Potion" in result
    assert "healing" in result

def test_search_item_not_found():
    result = search_i("missingno")

    assert result == "Oh no! Something went wrong, are you sure this Item exists?"

def test_search_ability():
    result = search_a("limber")

    assert "#7  Limber" in result

def test_search_ability_not_found():
    result = search_a("missingno")

    assert result == "Oh no! Something went wrong, are you sure this Ability exists?"
