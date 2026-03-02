import pytest
from app import process_input

def test_full_add_flow():
    assert process_input(5, "+", 3) == 8

def test_clear_like_reset_flow():
    # simulate "Clear" by starting a new calculation after an operation
    assert process_input(10, "-", 4) == 6
    assert process_input(0, "+", 0) == 0