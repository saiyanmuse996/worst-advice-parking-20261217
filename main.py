import os

ENTRY = "Dad said, 'Never pay for parking.' I've since paid $900 in tickets to save $6 an hour, which is technically a subscription."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "$900" in ENTRY and "$6 an hour" in ENTRY
    assert "\n" not in ENTRY and ENTRY.endswith("subscription.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
