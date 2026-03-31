import sys
import os
import pytest
import importlib

# SUPER IMPORTANT YOU FIND CONFIG.PY THIS WAY
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))
# # Now try importing

from backend.config import *
import backend.src.app.profile.profile as p

print("Current Working Directory:", os.getcwd())


def test_validateUsername_blank(monkeypatch):
    """PASS
    """
    input_test = ""
    monkeypatch.setattr('builtins.input', lambda _: input_test)
    testp = p.Profile()
    out = testp.validateUsername(True)
    
    assert out == "LEN"
    print(out)

def test_validateUsername_4numbers(monkeypatch):
    """PASS
    """
    input_test = "1234"
    monkeypatch.setattr('builtins.input', lambda _: input_test)
    testp = p.Profile()
    out = testp.validateUsername(True)
    
    assert out == "1234"
    print(out)

def test_validateUsername_4letters(monkeypatch):
    """PASS
    """
    input_test = "Nirb"
    monkeypatch.setattr('builtins.input', lambda _: input_test)
    testp = p.Profile()
    out = testp.validateUsername(True)
    
    assert out == "Nirb"
    print(out)

def test_validateUsername_allValid(monkeypatch):
    """PASS
    """
    input_test = "Aioni_Wentrav-4"
    monkeypatch.setattr('builtins.input', lambda _: input_test)
    testp = p.Profile()
    out = testp.validateUsername(True)
    
    assert out == input_test
    print(out)

def test_validateUsername_sevenUnderscores(monkeypatch):
    """PASS
    """
    input_test = "_______"
    monkeypatch.setattr('builtins.input', lambda _: input_test)
    testp = p.Profile()
    out = testp.validateUsername(True)
    
    assert out == input_test
    print(out)

def test_validateUsername_sevenUnderscoresWithAPoopEmojiInTheMiddle(monkeypatch):
    """PASS
    """
    input_test = "___💩____"
    monkeypatch.setattr('builtins.input', lambda _: input_test)
    testp = p.Profile()
    out = testp.validateUsername(True)
    
    assert out == "SYM"
    print(out)

def test_validateUsername_longAndInvalid(monkeypatch):
    """PASS
    """
    print("Current Working Directory:", os.getcwd())
    with open("./backend/tests/validatecharstest/invalid+long.txt", "r") as file:
        the_entire_bee_movie_script = file.read()


    monkeypatch.setattr('builtins.input', lambda _: the_entire_bee_movie_script)
    testp = p.Profile()
    out = testp.validateUsername(True)
    
    assert out == "SYM"
    print(out if out != the_entire_bee_movie_script else "[The entire Bee Movie script]")

def test_validateUsername_long(monkeypatch):
    """PASS
    """
    with open("./backend/tests/validatecharstest/long.txt", "r") as file:
        mind_electric = file.readline()

    monkeypatch.setattr('builtins.input', lambda _: mind_electric)
    testp = p.Profile()
    out = testp.validateUsername(True)
    
    assert out == "LEN"
    print(out)

def test_validateUsername_justinvalid(monkeypatch):
    """PASS
    """
    i = "J@lgabæff$#"
    monkeypatch.setattr('builtins.input', lambda _: i)
    testp = p.Profile()
    out = testp.validateUsername(True)
    
    assert out == "SYM"
    print(out)

def test_validateUsername_16chars(monkeypatch):
    """PASS
    """
    i = "orvintrellis_567"
    monkeypatch.setattr('builtins.input', lambda _: i)
    testp = p.Profile()
    out = testp.validateUsername(True)
    
    assert out == i
    print(out)

def test_validateUsername_unique(monkeypatch):
    i = "aioni-wentrav" 
    
    monkeypatch.setattr('builtins.input', lambda _: i)
    
    
    testp = p.Profile()
    monkeypatch.setattr(testp.dataManager, '_DEFAULT_DATABASE', "./backend/tests/dummyProfile.json")
    assert testp.dataManager._DEFAULT_DATABASE == "./backend/tests/dummyProfile.json"
    out = testp.validateUsername(True)
    
    assert out == "TAK"
    print(out)
