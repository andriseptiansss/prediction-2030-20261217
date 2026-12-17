import os

LINE = (
    "by 2030 a drone will drop my $6 noodles on the roof, "
    "text me a photo of them up there, and ask me to rate it 5 stars"
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
