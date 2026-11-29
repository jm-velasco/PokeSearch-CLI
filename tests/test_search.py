from pokesearch.cli import main
from pokesearch.search import search


def test_search_matches_substring():
    assert search("char") == ["charmander"]


def test_search_is_case_insensitive():
    assert search("PIKA") == ["pikachu"]


def test_search_no_results():
    assert search("missingno") == []


def test_cli_exit_codes(capsys):
    assert main(["eevee"]) == 0
    assert "eevee" in capsys.readouterr().out
    assert main(["missingno"]) == 1
