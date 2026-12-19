import os

LINE = (
    "My barber whispered 'trust the process' mid-haircut; I did, and my "
    "wedding album now stars a startled chess pawn in a rented suit."
)


def main():
    os.makedirs("/output", exist_ok=True)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
