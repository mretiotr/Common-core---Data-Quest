import random


def main() -> None:
    print("=== Game Data Alchemist ===")

    players: list[str] = [
        "Alice", "bob", "Charlie", "dylan",
        "Emma", "Gregory", "john", "kevin", "Liam",
    ]
    print()

    print(f"Initial list of players: {players}")

    # Capitalize all names
    all_capitalized: list[str] = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {all_capitalized}")

    # Only keep names that were already capitalized
    capitalized_only: list[str] = [
        name for name in players if name[0].isupper()
    ]
    print(f"New list of capitalized names only: {capitalized_only}")

    # Build dictionary with random scores
    scores: dict[str, int] = {
        name: random.randint(50, 1000) for name in all_capitalized
    }
    print()
    print(f"Score dict: {scores}")

    avg_score: float = sum(scores.values()) / len(scores)
    print(f"Score average is {avg_score:.2f}")

    high_scores: dict[str, int] = {
        name: score for name, score in scores.items() if score > avg_score
    }
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Unexpected error: {e}")
