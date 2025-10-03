from problem_5 import prolem_5


def test_example_1():
    triangle = [[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]
    assert prolem_5(triangle) == 11


def test_example_2():
    triangle = [[-1], [2, 3], [1, -1, -3], [4, 2, 1, 3]]
    assert prolem_5(triangle) == 0


if __name__ == "__main__":
    import pytest

    pytest.main([__file__])
