"""One-liner entry: Last Words at 1 Percent.

Why it fits the judge brief: phone's own voice at 1% battery; avoids the weak moves the brief names (begging the charger, promising to be good); specific true detail (buffering, full brightness, 47 tabs). Revised: tightened the death-scene to one breath — the joke lands on "47 tabs open", not on the setup.
"""
import os

LINE = 'Tell the group chat I died doing what I loved — buffering a video nobody asked for, at full brightness, with 47 tabs open.'

assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside gate 1..200"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
