from src.math_operations import add, sub

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
    assert add(-5, -5) == -10

def test_sub():
    assert sub(5, 3) == 2
    assert sub(0, 1) == -1
    assert sub(-1, -1) == 0
    assert sub(10, 5) == 5  

# def test_add_commutative_property():
#     assert add(7, 11) == add(11, 7)