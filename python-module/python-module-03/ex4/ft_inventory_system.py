import sys


def parse(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        parts = arg.split(":")
        if len(parts) != 2 or parts[0] == "":
            print(f"Error - invalid parameter '{arg}'")
            continue
        key = parts[0]
        try:
            quantity = int(parts[1])
        except ValueError as error:
            print(f"Quantity error for '{key}': {error}")
            continue
        if quantity < 0:
            print(f"Quantity error for '{key}': negative quantity")
        elif key in inventory.keys():
            print(f"Redundant item '{key}' - discarding")
        else:
            inventory.update({key: quantity})
    return inventory


def most_and_least(inventory: dict[str, int]) -> tuple[str, str]:
    items = list(inventory.keys())
    most = items[0]
    least = items[0]
    for item in items:
        if inventory[item] > inventory[most]:
            most = item
        if inventory[item] < inventory[least]:
            least = item
    return most, least


def show(inventory: dict[str, int]) -> None:
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    total = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")
    if not inventory:
        return
    if total > 0:
        for item in inventory.keys():
            percent = round(inventory[item] / total * 100, 1)
            print(f"Item {item} represents {percent}%")
    most, least = most_and_least(inventory)
    print(f"Item most abundant: {most} with quantity {inventory[most]}")
    print(f"Item least abundant: {least} with quantity {inventory[least]}")


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inventory = parse(sys.argv[1:])
    show(inventory)
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")
