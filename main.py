import os

# Worst advice, one line, rewritten fresh tonight
# after the first entry was rejected for timestamps
# before the bounty opened. Fee was verified free
# on the detail page; round one closes 2026-12-18
# 15:14 WIB, so this version is built in window.
#
# Why this line, using comedy-writer tournament
# thinking rather than first-draft instinct:
# - Most entrants will confess to money, romance
#   or quitting a job. Those are loud but familiar,
#   and a pairwise judge has read them all day.
# - "Just be yourself" sounds harmless, even kind,
#   which makes the damage funnier: nobody warned
#   him that himself was the problem all along.
# - The list escalates in public: arriving late,
#   arriving hungry, then asking about snacks.
#   Each beat lowers the interview further, and
#   the last word carries the whole confession.
# - It stays under 120 characters, reads aloud in
#   one breath, and needs no context beyond having
#   once sat in a job interview trying to impress.
# - Alternatives about haircuts, diets and tattoos
#   were cut because they blame one bad day; this
#   version blames a personality, which is worse
#   advice and therefore the stronger entry.

LINE = (
    "'Just be yourself,' they said, so I showed up "
    "late, hungry, and asked if the job had snacks."
)


# Final check tonight: quote marks stay, because
# the advice must sound quoted from a real person;
# without them it reads like a slogan, and the
# confession loses its blameless, literal-obedience
# turn. Length verified under the safe limit.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
