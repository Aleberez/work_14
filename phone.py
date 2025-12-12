class Phone:
    def __init__(
        self,
        brand: str,
        model: str,
        price: float,
        color: str,
        storage_gb: int,
        is_in_stock: bool,
    ) -> None:
        self.brand: str = brand
        self.model: str = model
        self.price: float = price
        self.color: str = color
        self.storage_gb: int = storage_gb
        self.is_in_stock: bool = is_in_stock

    def get_full_name(self) -> str:
        return f"{self.brand} {self.model}"

    def apply_discount(self, discount_percent: float) -> None:
        if discount_percent < 0 or discount_percent > 100:
            raise ValueError("Discount must be between 0 and 100")
        discount_amount = self.price * discount_percent / 100
        self.price = round(self.price - discount_amount, 2)

    def check_availability(self) -> str:
        return "In stock" if self.is_in_stock else "Out of stock"

    def __str__(self) -> str:
        availability = self.check_availability()
        return (
            f"{self.brand} {self.model} | {self.color} | "
            f"{self.storage_gb}GB | ${self.price} | {availability}"
        )


def test_phone_1():
    phone = Phone("Apple", "iPhone 15", 999.99, "Black", 256, True)
    assert phone.get_full_name() == "Apple iPhone 15"
    assert phone.check_availability() == "In stock"
    phone.apply_discount(15)
    assert phone.price == 849.99
    print(phone)


def test_phone_2():
    phone = Phone("Samsung", "Galaxy S24", 899.99, "White", 128, True)
    assert phone.get_full_name() == "Samsung Galaxy S24"
    assert phone.check_availability() == "In stock"
    phone.apply_discount(0)
    assert phone.price == 899.99
    print(phone)


def test_phone_3():
    phone = Phone("Xiaomi", "Redmi Note 13", 299.99, "Blue", 64, False)
    assert phone.get_full_name() == "Xiaomi Redmi Note 13"
    assert phone.check_availability() == "Out of stock"
    phone.apply_discount(25)
    assert phone.price == 224.99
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