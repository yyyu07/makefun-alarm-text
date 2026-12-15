"""make.fun entry: u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192

The premise is a text sent at 5 A.M. by an alarm clock that has
learned to type, and the comedy is that this absurd sender is
the most reasonable voice in the room.

Most alarm jokes lean on the snooze button: five more minutes,
one more tap, a negotiation everyone has heard before. This
entry skips that routine and stages a contract dispute instead.
The midnight self who set the alarm was optimistic and sincere;
the dawn self under the blanket would renegotiate everything.
The clock is not cruel, it is merely enforcing that earlier
agreement, while the pillow gets cast as would-be legal counsel
for the defence. Its flat, procedural refusal to accept any
amendment lands harder than shouting would, and the single
sentence keeps the voice terse, like a notice rather than a
rambling message: the clock states its terms and keeps ringing.
"""
import os

# Discarded: the clock begging not to be thrown across the room.
# Vivid, but it made the clock the victim and let the sleeper
# off the hook, which flattened the conflict.
# Discarded: escalating warnings in capital letters. Energetic,
# yet it sounded like every angry notification on a phone.
# Discarded: the clock bribing the sleeper with coffee. Cute,
# but the bribe softened the deadline and muddied who was
# actually in charge of the morning: the clock or the caffeine.

ENTRY = (
    "Your midnight self signed this deal, your pillow is not legal counsel, "
    "and I do not accept amendments."
)


def check_entry(text: str) -> None:
    """Guard the contest constraints before anything is written."""
    # A text that sprawls stops reading like a text at all.
    assert len(text) <= 140, "entry must fit within 140 characters"
    # One unbroken line keeps the delivery deadpan and quotable.
    assert "\n" not in text, "entry must stay on a single line"
    # The final period is the clock's signature: no reply invited.
    assert text.endswith("."), "entry must end with a period"


def main() -> None:
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
