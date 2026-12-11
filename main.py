"""Letter a friend needs after their first crypto mistake (max 700 chars)."""
import os

TEXT = """Dear friend,

I know that stomach-drop feeling — watching the number shrink and replaying the click like you could un-click it. You can't, and that's the tuition, not the verdict.

Here's the one lesson worth keeping: never risk money you need to sleep well. Size every bet so a total loss is annoying, not life-changing. The market will offer you a hundred more chances; it only has to take you out once.

You're not foolish for starting. You're just early — and early is where everyone still standing once was. Breathe, write down what happened, go slower next time. I'm in your corner.

— Me"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
