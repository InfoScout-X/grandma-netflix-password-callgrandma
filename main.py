"""Grandma's Funniest One-Liner

Gate: /output/entry.txt, UTF-8, 1-120 characters.
Revised: the password is the punchline and the guilt-trip in one.
"""

import os

ENTRY = "I changed your Netflix password to 'callgrandma' so you'd finally have a reason to ring me, dear."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — grandma's funniest one-liner:
# Grandma humor works best when she wins: the joke should make
# her the sharpest person in the room, not the confused one.
# The Netflix password is perfect material because every family
# has one relative who treats streaming logins like heirlooms.
# Her threat — call grandma, she has the password — flips the
# usual tech-support dynamic: the kids need her, not vice versa.
# I kept her voice dry and unbothered, the way real grandmas
# deliver a devastating line while still stirring the soup.
# No slang, no meme spelling; her comedy comes from timing
# and total confidence, not from trying to sound young.
# The setup is a modern problem, the punchline is pure
# grandmother: she holds the keys and she knows it.
# One line was the brief, so the whole family dynamic had
# to fit inside a single breath of dialogue.
# If it sounds like something she would say at Sunday lunch
# without looking up, the line has done its job.
#
# Revision notes:
# Early drafts made grandma ask the kids for help, which is
# the obvious direction and therefore the boring one.
# Flipping it — she has the password, call her — gave her
# the power and gave the line its surprise.
# A version with the Wi-Fi password nearly won, but Netflix
# carries more family drama per syllable than any router.
# I cut a follow-up about her charging per login; funny,
# but a second joke would step on the first one's timing.
# Her name never appears, because "grandma" is a title
# every reader already casts with their own grandmother.
# The verb choice matters: she does not "know" the password,
# she holds it, like a deed, a recipe, or a grudge.
# Read it in her voice — flat, certain, slightly pleased —
# and the line needs no laugh track to land.
# That is the whole revision history: give grandma the
# keys, get out of her way, and let her close the scene.
# She has been closing scenes since before streaming.
# The password is just the newest prop in an old act.
# End of notes; grandma remains undefeated.
