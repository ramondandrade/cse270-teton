import pytest
import json
from build_sentences import (get_seven_letter_word, parse_json_from_file, choose_sentence_structure,
                              get_pronoun, get_article, get_word, fix_agreement, build_sentence, structures)

def test_get_seven_letter_word(monkeypatch):
    # A word with 7 letters should come back in uppercase
    monkeypatch.setattr('builtins.input', lambda prompt: "example")
    assert get_seven_letter_word() == "EXAMPLE"

    # A word with less than 7 letters should raise a ValueError
    monkeypatch.setattr('builtins.input', lambda prompt: "short")
    with pytest.raises(ValueError):
        get_seven_letter_word()

def test_parse_json_from_file():
    data = parse_json_from_file("word_lists.json")
    assert isinstance(data, dict)
    assert "nouns" in data
    assert "verbs" in data
    assert "adjectives" in data
    assert "adverbs" in data
    assert "prepositions" in data

    # A file that does not exist should raise an error
    with pytest.raises(FileNotFoundError):
        parse_json_from_file("not_a_real_file.json")

def test_choose_sentence_structure():
    structure = choose_sentence_structure()
    assert structure in structures

def test_get_pronoun():
    pronoun = get_pronoun()
    assert pronoun in ["he", "she", "they", "I", "we"]

def test_get_article():
    article = get_article()
    assert article in ["a", "the"]

def test_get_word():
    words = ["apple", "book", "cat"]
    assert get_word("A", words) == "apple"
    assert get_word("B", words) == "book"
    assert get_word("C", words) == "cat"

def test_fix_agreement():
    # Rule 1: he/she adds an s to the verb two words ahead
    sentence = ["he", "quickly", "run"]
    fix_agreement(sentence)
    assert sentence == ["he", "quickly", "runs"]

    sentence = ["she", "slowly", "walk"]
    fix_agreement(sentence)
    assert sentence == ["she", "slowly", "walks"]

    # Rule 2: 'a' becomes 'an' when the noun starts with a vowel
    sentence = ["a", "big", "apple"]
    fix_agreement(sentence)
    assert sentence == ["an", "big", "apple"]

    # Rule 2: 'a' stays 'a' when the noun starts with a consonant
    sentence = ["a", "big", "cat"]
    fix_agreement(sentence)
    assert sentence == ["a", "big", "cat"]

    # Rule 3: 'the' at the start adds an s to the verb four words ahead
    sentence = ["the", "happy", "cat", "quickly", "jump"]
    fix_agreement(sentence)
    assert sentence == ["the", "happy", "cat", "quickly", "jumps"]

    # No changes when there is nothing to fix
    sentence = ["they", "quickly", "run"]
    fix_agreement(sentence)
    assert sentence == ["they", "quickly", "run"]

def test_build_sentence():
    data = parse_json_from_file("word_lists.json")

    # This structure uses every part of speech
    structure = ["PRO", "ADV", "VERB", "ART", "ADJ", "NOUN", "PREP", "ART", "ADJ", "NOUN"]
    sentence = build_sentence("ABCDEFG", structure, data)

    assert isinstance(sentence, str)
    assert sentence[0].isupper()
    assert len(sentence.split()) == len(structure)
    assert data["adverbs"][0] in sentence      # A -> first adverb
    assert data["adjectives"][2] in sentence   # C -> third adjective
    assert data["nouns"][3] in sentence        # D -> fourth noun
