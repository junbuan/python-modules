import sys


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = {}
    for arg in sys.argv[1:]:
        if ":" not in arg:
            print(f"Error - invalid parameter '{arg}'")
            continue
        key, val = arg.split(":", 1)
        if key in inventory:
            print(f"Redundant item '{key}' - discarding")
            continue
        try:
            value = int(val)
        except ValueError as e:
            print(f"Quantity error for '{key}': {e}")
            continue
        inventory[key] = value
    print(f"Got inventory: {inventory}")
    items = list(inventory.keys())
    print(f"Item list: {items}")
    total = sum(list(inventory.values()))
    print(f"Total quantity of the {len(inventory)} items: {total}")
    if total != 0:
        for name in items:
            percent = (inventory[name] / total) * 100
            print(f"Item {name} represents {round(percent, 1)}%")
    if len(items) > 0:
        most_item = items[0]
        least_item = items[0]
        for name in items:
            if inventory[name] > inventory[most_item]:
                most_item = name
            if inventory[name] < inventory[least_item]:
                least_item = name
        print(f"Item most abundant: {most_item} "
              f"with quantity {inventory[most_item]}")
        print(f"Item least abundant: {least_item} "
              f"with quantity {inventory[least_item]}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")
