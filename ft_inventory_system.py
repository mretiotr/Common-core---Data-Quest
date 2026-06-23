import sys


def main() -> None:
    print("=== Inventory System Analysis ===")
    args = sys.argv[1:]
    inventory: dict[str, int] = {}

    for arg in args:
        try:
            item, qty_str = [x.strip() for x in arg.split(":")]
            qty: int = int(qty_str)  # konvertim i sigurt në int
            if item in inventory:
                print(f"Redundant item '{item}' - discarding")
                continue
            inventory[item] = qty
        except ValueError as e:
            if ":" in arg:
                print(f"Quantity error for '{arg}': {e}")
            else:
                print(f"Error - invalid parameter '{arg}'")

    if not inventory:
        print("No valid inventory provided.")
        return

    print(f"Got inventory: {inventory}")
    items = list(inventory.keys())
    print(f"Item list: {items}")
    total: int = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total}")

    for item, qty in inventory.items():
        percentage: float = round(qty / total * 100, 1)
        print(f"Item {item} represents {percentage}%")

    most = max(inventory.items(), key=lambda x: x[1])
    least = min(inventory.items(), key=lambda x: x[1])
    print(f"Item most abundant: {most[0]} with quantity {most[1]}")
    print(f"Item least abundant: {least[0]} with quantity {least[1]}")

    inventory["magic_item"] = 1
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Unexpected error: {e}")
