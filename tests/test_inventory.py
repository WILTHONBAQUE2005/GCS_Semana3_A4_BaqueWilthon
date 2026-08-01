"""Pruebas unitarias del sistema básico de inventario."""

import sys
import unittest
from pathlib import Path
from time import perf_counter


SRC_DIRECTORY = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIRECTORY))

from inventory import Inventory


class TestInventory(unittest.TestCase):
    """Pruebas de las operaciones principales del inventario."""

    def setUp(self) -> None:
        self.inventory = Inventory(minimum_stock=5)

    def test_register_product(self) -> None:
        product = self.inventory.register_product(
            "P001",
            "Teclado",
            10,
            25.50,
        )

        self.assertEqual(product["code"], "P001")
        self.assertEqual(product["name"], "Teclado")
        self.assertEqual(product["stock"], 10)
        self.assertEqual(self.inventory.total_products(), 1)

    def test_reject_duplicate_code(self) -> None:
        self.inventory.register_product("P001", "Teclado", 10, 25.50)

        with self.assertRaises(ValueError):
            self.inventory.register_product("P001", "Otro teclado", 5, 20.00)

    def test_update_stock(self) -> None:
        self.inventory.register_product("P001", "Teclado", 10, 25.50)

        product = self.inventory.update_stock("P001", -3)

        self.assertEqual(product["stock"], 7)

    def test_reject_negative_stock(self) -> None:
        self.inventory.register_product("P001", "Teclado", 2, 25.50)

        with self.assertRaises(ValueError):
            self.inventory.update_stock("P001", -3)

    def test_search_products(self) -> None:
        self.inventory.register_product("P001", "Teclado", 10, 25.50)
        self.inventory.register_product("P002", "Mouse", 4, 12.75)

        results = self.inventory.search_products("mouse")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["code"], "P002")

    def test_low_stock_report(self) -> None:
        self.inventory.register_product("P001", "Teclado", 10, 25.50)
        self.inventory.register_product("P002", "Mouse", 4, 12.75)
        self.inventory.register_product("P003", "Cable", 5, 4.00)

        results = self.inventory.low_stock_report()

        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["code"], "P002")
        self.assertEqual(results[1]["code"], "P003")
    def test_search_performance_rnf_007(self) -> None:
        for index in range(1000):
            self.inventory.register_product(
                f"P{index:04d}",
                f"Producto {index}",
                10,
                1.00,
            )

        durations = []

        for _ in range(20):
            start_time = perf_counter()
            results = self.inventory.search_products("Producto")
            durations.append(perf_counter() - start_time)

        compliant_searches = sum(
            duration <= 2.0 for duration in durations
        )

        self.assertEqual(len(results), 1000)
        self.assertGreaterEqual(compliant_searches, 19)

if __name__ == "__main__":
    unittest.main()
