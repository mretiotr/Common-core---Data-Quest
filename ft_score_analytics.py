import sys


def main() -> None:
    print("=== Player Score Analytics ===")
    args: list[str] = sys.argv[1:]

    if not args:
        print(
            "No scores provided. Usage: "
            "python3 ft_score_analytics.py <score1> <score2> ..."
        )
        return

    scores: list[int] = []
    for arg in args:
        try:
            scores.append(int(arg))
        except ValueError:
            print(f"Invalid parameter: '{arg}'")

    if not scores:
        print(
            "No scores provided. Usage: "
            "python3 ft_score_analytics.py <score1> <score2> ..."
        )
        return

    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    total: int = sum(scores)
    print(f"Total score: {total}")
    average: float = total / len(scores)
    print(f"Average score: {average}")
    high: int = max(scores)
    print(f"High score: {high}")
    low: int = min(scores)
    print(f"Low score: {low}")
    score_range: int = high - low
    print(f"Score range: {score_range}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Unexpected error: {e}")
