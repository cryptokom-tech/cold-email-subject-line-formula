"""Candidate subject-line formulas judged against the published brief.

Brief (in order): 1) on-subject: one reusable fill-in formula + one filled
example, under 40 words; 2) practicality: a busy stranger would actually
open it, clear at a glance, short, no spam gimmicks; 3) specificity: concrete
details about recipient/offer, not vague praise; 4) reusability: few obvious
slots, works for another recipient/offer/sender; 5) craft: natural, compact,
example follows the formula exactly.

Winner: D. It uses the classic "How X can Y" opener a busy stranger reads at
a glance, with no gimmick; the number sits inside a concrete result (cut
churn 20%) rather than leading as a sales claim; three obvious slots
([Company], [Specific result], [Timeframe]); the example follows the formula
word for word. Total: 18 words, ~111 characters.

A is the runner-up: punchy and specific, but the leading percentage plus a
question mark reads slightly more salesy than D's plain statement.
B's "Quick question" opener is overused, and its example offer ("a free
audit") is vague where the brief wants specifics.
C's "fixed in" is a promise that can read as spam, and "slow onboarding" is
less concrete than a numbered result.
E's "no setup needed" is a generic claim, not a specific detail.
"""

CANDIDATES = {
    "A": (
        'Formula: "[Specific result] for [Company] in [Timeframe]?"\n'
        'Example: "40% faster invoicing for Acme in 14 days?"'
    ),
    "B": (
        'Formula: "Quick question about [Recipient\'s goal] \u2014 '
        '[Your offer] for [Company]"\n'
        'Example: "Quick question about cutting churn \u2014 '
        'a free audit for Acme"'
    ),
    "C": (
        'Formula: "[Company]\'s [Problem], fixed in [Timeframe]"\n'
        'Example: "Acme\'s slow onboarding, fixed in 2 weeks"'
    ),
    "D": (
        'Formula: "How [Company] can [Specific result] in [Timeframe]"\n'
        'Example: "How Acme can cut churn 20% in 30 days"'
    ),
    "E": (
        'Formula: "[Result] for [Company] \u2014 no [Common friction]"\n'
        'Example: "Faster invoicing for Acme \u2014 no setup needed"'
    ),
}

WINNER = "D"

if __name__ == "__main__":
    for key, text in CANDIDATES.items():
        words = len(text.split())
        print(f"--- {key} ({words} words, {len(text.encode())} bytes) ---")
        print(text)
    print(f"\nWinner: {WINNER}")
