from typing import Any


class ItemService:
    """Provides read operations for an in-memory collection of items."""

    def __init__(self, items: list[dict[str, Any]] | None = None) -> None:
        self.items = list(items) if items is not None else [
            {"id": 1, "name": "Wireless Mouse", "price": 29.99},
            {"id": 2, "name": "Mechanical Keyboard", "price": 89.50},
            {"id": 3, "name": "27-inch Monitor", "price": 249.99},
            {"id": 4, "name": "USB-C Hub", "price": 39.95},
            {"id": 5, "name": "Laptop Stand", "price": 34.99},
            {"id": 6, "name": "Noise-Cancelling Headphones", "price": 179.00},
            {"id": 7, "name": "Webcam", "price": 69.99},
            {"id": 8, "name": "Portable SSD", "price": 119.95},
            {"id": 9, "name": "Desk Lamp", "price": 44.50},
            {"id": 10, "name": "Ergonomic Chair", "price": 399.00},
        ]

    def get_all(self) -> list[dict[str, Any]]:
        """Return all items."""
        return list(self.items)

    def get_by_id(self, item_id: Any) -> dict[str, Any] | None:
        """Return the item with the matching ID, or None when no match exists."""
        return next(
            (item for item in self.items if item.get("id") == item_id),
            None,
        )

    def recommended_only(self) -> None:
        # this is just for fun.
        pass
