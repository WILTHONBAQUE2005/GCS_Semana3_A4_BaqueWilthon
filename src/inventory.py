"""Implementación mínima de un sistema de inventario."""

from typing import Dict, List


Product = Dict[str, object]


class Inventory:
    """Gestiona productos y existencias en memoria."""

    def __init__(self, minimum_stock: int = 5) -> None:
        if minimum_stock < 0:
            raise ValueError("El stock mínimo no puede ser negativo.")

        self.minimum_stock = minimum_stock
        self._products: Dict[str, Product] = {}

    @staticmethod
    def _normalize_code(code: str) -> str:
        """Valida y normaliza el código de un producto."""

        if not isinstance(code, str):
            raise TypeError("El código debe ser texto.")

        normalized_code = code.strip().upper()

        if not normalized_code:
            raise ValueError("El código no puede estar vacío.")

        return normalized_code

    def register_product(
        self,
        code: str,
        name: str,
        stock: int,
        price: float,
    ) -> Product:
        """Registra un producto utilizando un código único."""

        normalized_code = self._normalize_code(code)

        if not isinstance(name, str):
            raise TypeError("El nombre debe ser texto.")

        normalized_name = name.strip()

        if not normalized_name:
            raise ValueError("El nombre no puede estar vacío.")

        if normalized_code in self._products:
            raise ValueError("El código del producto ya existe.")

        if not isinstance(stock, int):
            raise TypeError("El stock debe ser un número entero.")

        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")

        if price < 0:
            raise ValueError("El precio no puede ser negativo.")

        product: Product = {
            "code": normalized_code,
            "name": normalized_name,
            "stock": stock,
            "price": round(float(price), 2),
        }

        self._products[normalized_code] = product
        return product.copy()

    def update_stock(self, code: str, quantity: int) -> Product:
        """Registra una entrada o salida de existencias."""

        normalized_code = self._normalize_code(code)

        if normalized_code not in self._products:
            raise KeyError("El producto no existe.")

        if not isinstance(quantity, int):
            raise TypeError("La cantidad debe ser un número entero.")

        current_stock = int(self._products[normalized_code]["stock"])
        new_stock = current_stock + quantity

        if new_stock < 0:
            raise ValueError("La operación dejaría un stock negativo.")

        self._products[normalized_code]["stock"] = new_stock
        return self._products[normalized_code].copy()

    def search_products(self, term: str) -> List[Product]:
        """Busca productos mediante el código o nombre."""

        if not isinstance(term, str):
            raise TypeError("El término de búsqueda debe ser texto.")

        normalized_term = term.strip().lower()

        if not normalized_term:
            return []

        results = [
            product.copy()
            for product in self._products.values()
            if normalized_term in str(product["code"]).lower()
            or normalized_term in str(product["name"]).lower()
        ]

        return sorted(results, key=lambda product: str(product["code"]))

    def low_stock_report(self) -> List[Product]:
        """Devuelve productos con existencias iguales o menores al mínimo."""

        results = [
            product.copy()
            for product in self._products.values()
            if int(product["stock"]) <= self.minimum_stock
        ]

        return sorted(results, key=lambda product: str(product["code"]))

    def total_products(self) -> int:
        """Devuelve el número de productos registrados."""

        return len(self._products)


def main() -> None:
    """Ejecuta una demostración básica."""

    inventory = Inventory(minimum_stock=5)

    inventory.register_product("P001", "Teclado", 10, 25.50)
    inventory.register_product("P002", "Mouse", 4, 12.75)
    inventory.update_stock("P001", -2)

    print("Sistema básico de inventario - versión 1.0")
    print("Productos encontrados:")
    print(inventory.search_products("P"))
    print("Reporte de stock bajo:")
    print(inventory.low_stock_report())


if __name__ == "__main__":
    main()