
from quay_thuoc import DrugArray, make_shelf, add_drug, search_drug, sell_drug


def test_initial_shelf():
    shelf = make_shelf()

    assert shelf.size == 3
    assert shelf.capacity == 4
    assert shelf.copies == 3

    print("Mục 1: Đạt")


def test_append_and_resize():
    shelf = DrugArray()

    for i in range(9):
        shelf.append([f"LC{i:03}", f"Thuoc {i}", 10])

    assert shelf.size == 9
    assert shelf.capacity == 16
    assert shelf.copies == 15

    print("Mục 2: Đạt")


def test_items():
    shelf = DrugArray()

    for i in range(5):
        shelf.append([f"LC{i:03}", f"Thuoc {i}", 10])

    assert len(list(shelf.items())) == 5

    print("Mục 3: Đạt")


def test_find():
    shelf = make_shelf()

    assert shelf.find("LC101") == 0
    assert shelf.checks == 1

    assert shelf.find("LC103") == 2
    assert shelf.checks == 3

    assert shelf.find("LC999") == -1
    assert shelf.checks == 3

    print("Mục 4: Đạt")


def test_business():
    shelf = make_shelf()

    result = add_drug(shelf, "lc102", "", 10)
    assert result[0] is True
    assert shelf._data[1][2] == 25

    result = add_drug(shelf, "LC104", "Men vi sinh Biolactyl", 30)
    assert result[0] is True
    assert shelf.size == 4

    result = sell_drug(shelf, "LC101", 5)
    assert result[0] is True
    assert shelf._data[0][2] == 19

    result = sell_drug(shelf, "LC101", 100)
    assert result[0] is False
    assert shelf._data[0][2] == 19

    print("Mục 5: Đạt")


def test_invalid_data():
    shelf = make_shelf()

    old_size = shelf.size
    old_capacity = shelf.capacity

    assert add_drug(shelf, "ABC", "Thuoc", 10)[0] is False
    assert add_drug(shelf, "LC104", "", 10)[0] is False
    assert add_drug(shelf, "LC104", "Thuoc", -1)[0] is False
    assert sell_drug(shelf, "LC999", 1)[0] is False

    assert shelf.size == old_size
    assert shelf.capacity == old_capacity

    print("Mục 6: Đạt")


if __name__ == "__main__":
    test_initial_shelf()
    test_append_and_resize()
    test_items()
    test_find()
    test_business()
    test_invalid_data()

    print("Đã hoàn thành kiểm tra.")
