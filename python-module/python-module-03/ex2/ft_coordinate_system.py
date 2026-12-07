import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        line = input("Enter new coordinates as floats in format 'x,y,z': ")
        parts = line.split(",")
        if line.count(",") != 2:
            print("Invalid syntax")
            continue
        coords: list[float] = []
        for part in parts:
            try:
                coords.append(float(part))
            except ValueError as error:
                print(f"Error on parameter '{part.strip()}': {error}")
                break
        else:
            return (coords[0], coords[1], coords[2])


def distance(a: tuple[float, float, float],
             b: tuple[float, float, float]) -> float:
    return round(math.sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
                           + (b[2] - a[2]) ** 2), 4)


def main() -> None:
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    pos = get_player_pos()
    print(f"Got a first tuple: {pos}")
    print(f"It includes: X={pos[0]}, Y={pos[1]}, Z={pos[2]}")
    print(f"Distance to center: {distance((0.0, 0.0, 0.0), pos)}\n")
    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    print(f"Distance between the 2 sets of coordinates: "
          f"{distance(pos, pos2)}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nNo more input, bye!")
