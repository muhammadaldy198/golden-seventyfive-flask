# SPDX-License-Identifier: MIT
import os

# Golden Seventy-Five Decigram: 75g, 15.0g fragrance + 60g alcohol.
# Vanilla heaviest 2.4g, bergamot smallest 0.2g. Checkpoints 5.8/12.8/15.0.
RECIPE = (
    "Golden Seventy-Five Decigram, a J'adore-inspired perfume for "
    "one 75g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 60g perfumer's alcohol, "
    "base first: vanilla 2.4g, musk 1.6g, cedar 1.0g, blackberry "
    "0.8g; scale checkpoint 5.8g, reweigh if it misses. Heart "
    "next: jasmine 1.9g, rose 1.5g, lily-of-the-valley 0.9g, "
    "tuberose 0.7g, freesia 0.6g, plum 0.6g, orchid 0.5g, violet "
    "0.3g; checkpoint 12.8g. Top last: pear 0.6g, magnolia 0.5g, "
    "melon 0.3g, peach 0.3g, mandarin 0.3g, bergamot 0.2g, "
    "smallest because it shouts; checkpoint 15.0g fragrance. If "
    "any supplier IFRA limit is lower, cut that note to the limit "
    "and top up with alcohol. Cap, shake daily the first week, "
    "cure cool and dark 28 days; paper-test day 7 and 21, pear "
    "first, jasmine-rose heart, vanilla-musk trail. Patch test "
    "one spray on your inner forearm, wait 24 hours, wash off if "
    "it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
