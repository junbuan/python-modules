import math


def distance_between(pos1: tuple[float, float, float],
                     pos2: tuple[float, float, float]) -> float:
    x1, y1, z1 = pos1
    x2, y2, z2 = pos2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def get_player_pos() -> tuple[float, float, float]:
    while True:
        pos = input("Enter new coordinates as floatsin format'x,y,z': ")
        try:
            x_str, y_str, z_str = pos.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        current = x_str
        try:
            x = float(x_str)
            current = y_str
            y = float(y_str)
            current = z_str
            z = float(z_str)
        except ValueError as e:
            print(f"Error on parameter '{current.strip()}': {e}")
            continue
        return (x, y, z)


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")
    pos1 = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes X={pos1[0]} Y={pos1[1]} Z={pos1[2]}")
    mid = (0.0, 0.0, 0.0)
    print(f"Distance to center: {round(distance_between(mid, pos1), 4)}")
    print()
    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    print(f"Distance between 2 sets of coordinates "
          f"{round(distance_between(pos2, pos1), 4)}")
