def main() -> None:
    print("=== Achievement Tracker System ===\n")

    players: dict[str, set[str]] = {
        "Alice": {
            "Crafting Genius", "World Savior", "Master Explorer",
            "Collector Supreme", "Untouchable", "Boss Slayer",
        },
        "Bob": {
            "Crafting Genius", "Strategist", "World Savior",
            "Master Explorer", "Unstoppable", "Collector Supreme",
            "Untouchable",
        },
        "Charlie": {
            "Strategist", "Speed Runner", "Survivor", "Master Explorer",
            "Treasure Hunter", "First Steps", "Collector Supreme",
            "Untouchable", "Sharp Mind",
        },
        "Dylan": {
            "Strategist", "Speed Runner", "Unstoppable",
            "Untouchable", "Boss Slayer",
        },
    }

    for name, achievements in players.items():
        print(f"Player {name}: {achievements}")

    all_achievements = set.union(*players.values())
    common_achievements = set.intersection(*players.values())

    print(f"\nAll distinct achievements: {all_achievements}\n")
    print(f"Common achievements: {common_achievements}\n")

    for name, achievements in players.items():
        others = set.union(*(players[o] for o in players if o != name))
        unique = achievements - others
        missing = all_achievements - achievements
        print(f"Only {name} has: {unique}")
        print(f"{name} is missing: {missing}\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Unexpected error: {e}")
