import pytest
from batch_calculator import process_calculation

def test_multiply_batch():

    test_result_multiply = process_calculation("multiply", "9", "7")
    assert test_result_multiply == ("OK", 63.0, "")

def test_divide_batch():

    test_result_divide = process_calculation("divide", "63", "3")
    assert test_result_divide == ("OK", 21.0, "")

def test_add_batch():

    test_result_add = process_calculation("add", "23", "6")
    assert test_result_add == ("OK", 29.0, "")

def test_subtract_batch():

    test_result_subtract = process_calculation("subtract", "25", "2")
    assert test_result_subtract == ("OK", 23.0, "")
