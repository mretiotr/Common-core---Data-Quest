import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        try:
            coords = input(
                "Enter new coordinates as floats in format 'x, y, z': "
            )
            parts = [p.strip() for p in coords.split(",")]
            if len(parts) != 3:
                print("Invalid syntax")
                continue
            x, y, z = map(float, parts)
            return (x, y, z)
        except ValueError as e:
            print(f"Error on parameter: {e}")


def distance_to_center(pos: tuple[float, float, float]) -> float:
    return math.sqrt(pos[0] ** 2 + pos[1] ** 2 + pos[2] ** 2)


def distance_between(
    p1: tuple[float, float, float], p2: tuple[float, float, float]
) -> float:
    return math.sqrt(
        (p2[0] - p1[0]) ** 2
        + (p2[1] - p1[1]) ** 2
        + (p2[2] - p1[2]) ** 2
    )


def main() -> None:
    print("=== Game Coordinate System ===")

    print("\nGet a first set of coordinates")
    pos1 = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
    print(f"Distance to center: {round(distance_to_center(pos1), 4)}")

    print("\nGet a second set of coordinates")
    pos2 = get_player_pos()
    print(
        f"Distance between the 2 sets of coordinates: "
        f"{round(distance_between(pos1, pos2), 4)}"
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Unexpected error: {e}")
