import pytest
from functions_db import insert_db, delete_db, update_db, value_exists

def test_returns_true_when_value_exists():
  database = ["Arroz", "Feijão", "Café"]

  result = value_exists(database, "Café")

  assert result == True

def test_returns_false_when_value_does_not_exist():
  database = ["Arroz", "Feijão", "Café"]

  result = value_exists(database, "Leite")

  assert result == False