
class DrugArray:
    def __init__(self):
        self._data = [None] * 1
        self.size = 0
        self.capacity = 1
        self.copies = 0
        self.checks = 0

    def _resize(self):
        new_capacity = self.capacity * 2
        new_data = [None] * new_capacity

        for i in range(self.size):
            new_data[i] = self._data[i]
            self.copies += 1

        self._data = new_data
        self.capacity = new_capacity

    def append(self, drug):
        if self.size == self.capacity:
            self._resize()

        self._data[self.size] = drug
        self.size += 1

    def find(self, code):
        self.checks = 0
        code = code.strip().upper()

        for i in range(self.size):
            self.checks += 1

            if self._data[i][0] == code:
                return i

        return -1

    def items(self):
        for i in range(self.size):
            yield self._data[i]


def make_shelf():
    shelf = DrugArray()

    shelf.append(["LC101", "Panadol Extra", 24])
    shelf.append(["LC102", "Berberin", 15])
    shelf.append(["LC103", "Vitamin C 500mg", 40])

    return shelf


def add_drug(shelf, code, name, quantity):
    code = code.strip().upper()
    name = name.strip()

    if not code.startswith("LC") or len(code) != 5 or not code[2:].isdigit():
        return False, "Mã thuốc không hợp lệ."

    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        return False, "Số hộp phải là số nguyên dương."

    index = shelf.find(code)

    if index != -1:
        shelf._data[index][2] += quantity
        return True, f"Đã cộng thêm {code}: còn {shelf._data[index][2]} hộp."

    if not name:
        return False, "Tên thuốc không được để trống."

    shelf.append([code, name, quantity])

    return True, f"Đã thêm mới {code}: còn {quantity} hộp."


def search_drug(shelf, code):
    index = shelf.find(code)

    if index == -1:
        return f"Không có thuốc này (so sánh {shelf.checks} mã)."

    drug = shelf._data[index]

    return f"Vị trí {index}: {drug[1]}, còn {drug[2]} hộp (so sánh {shelf.checks} mã)."


def sell_drug(shelf, code, quantity):
    code = code.strip().upper()

    if not code.startswith("LC") or len(code) != 5 or not code[2:].isdigit():
        return False, "Mã thuốc không hợp lệ."

    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        return False, "Số hộp phải là số nguyên dương."

    index = shelf.find(code)

    if index == -1:
        return False, "Không có thuốc này."

    drug = shelf._data[index]

    if quantity > drug[2]:
        return False, "Không đủ số hộp để bán."

    drug[2] -= quantity

    return True, f"Đã bán {quantity} hộp {code}: còn {drug[2]} hộp."
