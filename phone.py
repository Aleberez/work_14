class Phone:
    def __init__(
        self,
        company: str,
        name: str,
        cost: float,
        colour: str,
        memory: int,
        available: bool,
    ) -> None:
        self.company: str = company
        self.name: str = name
        self.cost: float = cost
        self.colour: str = colour
        self.memory: int = memory
        self.available: bool = available

    def get_full_name(self) -> str:
        return f"{self.company} {self.name}"

    def apply_discount(self, discount_percent: float) -> None:
        if discount_percent < 0 or discount_percent > 100:
            raise ValueError("Discount must be between 0 and 100")
        discount_amount = self.cost * discount_percent / 100
        self.cost = round(self.cost - discount_amount, 2)

    def check_availability(self) -> str:
        return "In stock" if self.available else "Out of stock"

    def __str__(self) -> str:
        stock_status = self.check_availability()
        return (
            f"{self.company} {self.name} | {self.colour} | "
            f"{self.memory}GB | ${self.cost} | {stock_status}"
        )


def test_phone_1():
    phone = Phone("Apple", "iPhone 15", 999.99, "Black", 256, True)
    assert phone.get_full_name() == "Apple iPhone 15"
    assert phone.check_availability() == "In stock"
    phone.apply_discount(15)
    assert phone.cost == 849.99
    print(phone)


def test_phone_2():
    phone = Phone("Samsung", "Galaxy S24", 899.99, "White", 128, True)
    assert phone.get_full_name() == "Samsung Galaxy S24"
    assert phone.check_availability() == "In stock"
    phone.apply_discount(0)
    assert phone.cost == 899.99
    print(phone)


def test_phone_3():
    phone = Phone("Xiaomi", "Redmi Note 13", 299.99, "Blue", 64, False)
    assert phone.get_full_name() == "Xiaomi Redmi Note 13"
    assert phone.check_availability() == "Out of stock"
    phone.apply_discount(25)
    assert phone.cost == 224.99
    print(phone)


def test_phone_4():
    phone = Phone("Google", "Pixel 8", 799.99, "Green", 256, True)
    assert phone.get_full_name() == "Google Pixel 8"
    assert phone.check_availability() == "In stock"
    try:
        phone.apply_discount(150)
    except ValueError as e:
        print(f"Correctly got error: {e}")
    print(phone)


test_phone_1()
test_phone_2()
test_phone_3()
test_phone_4()