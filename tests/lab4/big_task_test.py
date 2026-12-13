
import unittest
from src.lab4.big_task import (
    Order,
    OrderValidator,
    OrderProcessor,
    OrderWriter
)


class TestOrder(unittest.TestCase):

    def test_create_order(self):
        order = Order(
            "12345",
            "Молоко, Хлеб",
            "Иванов Иван",
            "Россия. Москва. Москва. Пушкина",
            "+7-921-456-78-90",
            "MAX"
        )

        self.assertEqual(order.order_id, "12345")
        self.assertEqual(order.customer, "Иванов Иван")
        self.assertEqual(order.priority, "MAX")


class TestOrderValidator(unittest.TestCase):

    def test_check_address(self):
        validator = OrderValidator()

        self.assertTrue(
            validator.check_address(
                "Россия. Москва. Москва. Пушкина"
            )
        )

    def test_wrong_address(self):
        validator = OrderValidator()

        self.assertFalse(
            validator.check_address(
                "Россия. Москва. Пушкина"
            )
        )

    def test_empty_address(self):
        validator = OrderValidator()

        self.assertFalse(validator.check_address(""))

    def test_check_phone(self):
        validator = OrderValidator()

        self.assertTrue(
            validator.check_phone("+7-921-456-78-90")
        )

    def test_wrong_phone(self):
        validator = OrderValidator()

        self.assertFalse(
            validator.check_phone("+34-93-1234-567")
        )

    def test_empty_phone(self):
        validator = OrderValidator()

        self.assertFalse(validator.check_phone(""))


class TestOrderProcessor(unittest.TestCase):

    def test_count_products(self):
        processor = OrderProcessor()

        result = processor.count_products(
            "Молоко, Хлеб, Молоко"
        )

        self.assertEqual(
            result,
            {"Молоко": 2, "Хлеб": 1}
        )

    def test_format_products(self):
        processor = OrderProcessor()

        result = processor.format_products(
            "Молоко, Хлеб, Молоко"
        )

        self.assertEqual(result, "Молоко x2, Хлеб")

    def test_format_address(self):
        processor = OrderProcessor()

        result = processor.format_address(
            "Россия. Москва. Москва. Пушкина"
        )

        self.assertEqual(result, "Москва. Москва. Пушкина")

    def test_sort_orders(self):
        processor = OrderProcessor()

        order1 = Order(
            "1", "Хлеб", "Иванов",
            "Франция. Регион. Город. Улица",
            "+7-921-456-78-90", "LOW"
        )

        order2 = Order(
            "2", "Молоко", "Петров",
            "Россия. Регион. Город. Улица",
            "+7-921-456-78-90", "LOW"
        )

        order3 = Order(
            "3", "Сыр", "Сидоров",
            "Россия. Регион. Город. Улица",
            "+7-921-456-78-90", "MAX"
        )

        result = processor.sort_orders([order1, order2, order3])

        self.assertEqual(
            [order.order_id for order in result],
            ["3", "2", "1"]
        )

    def test_filter_orders(self):
        processor = OrderProcessor()

        correct = Order(
            "12345", "Молоко", "Иванов",
            "Россия. Москва. Москва. Пушкина",
            "+7-921-456-78-90", "MAX"
        )

        incorrect = Order(
            "54321", "Хлеб", "Петров",
            "Россия. Москва. Пушкина",
            "+34-93-1234-567", "LOW"
        )

        correct_orders, incorrect_orders = processor.filter_orders(
            [correct, incorrect]
        )

        self.assertEqual(len(correct_orders), 1)
        self.assertEqual(len(incorrect_orders), 1)


class TestOrderWriter(unittest.TestCase):

    def test_write_invalid_orders(self):
        writer = OrderWriter()

        order = Order(
            "12345",
            "Молоко",
            "Иванов Иван",
            "",
            "+34-93-1234-567",
            "MAX"
        )

        result = writer.write_invalid_orders([order])

        self.assertEqual(
            result,
            "12345;2;+34-93-1234-567\n12345;1;no data\n"
        )


if __name__ == "__main__":
    unittest.main()
