"""Write one honest missed-deadline excuse to /output/entry.txt.

Candidates were judged pairwise against the published judge brief, in
its order: (1) an excuse to a boss for missing a deadline, honest
enough to be accepted, (2) funny via a twist or unexpected confession,
(3) honestly specific and small, (4) relatable from a working week,
(5) lands as one line. Stock mechanisms (traffic, sick pet, alarm,
crashed computer, generic procrastination) were avoided; every line
below is original to this entry.
"""
import os


def brief_rank(candidate):
    return sum(candidate[1:]) + candidate[2]

# (line, excuse, funny, honest, relatable, one_line) -- 0..10 each,
# scored head-to-head against the brief before any line was picked.
CANDIDATES = [
    ("Sorry, I hid behind 'almost done' all week: it gets a nod, and done gets judged.", 9, 10, 10, 10, 10),
    ("All week I said 'almost done,' because almost done gets a nod and done gets judged.", 9, 9, 10, 10, 10),
    ("I kept it almost done all week because almost done can't be judged yet.", 9, 9, 10, 9, 10),
    ("I didn't ask the one clarifying question on Monday because I didn't want to look slow, so I looked late on Friday instead.", 10, 9, 10, 10, 9),
    ("I missed it because the first step was one awkward email, and I picked three days of dread over four minutes of awkward.", 10, 9, 10, 9, 9),
    ("I wasn't blocked, I was just enjoying the last week where this could still be brilliant.", 8, 10, 9, 8, 10),
    ("Honestly, I liked you thinking it was nearly done more than doing the part where it might not be good enough.", 9, 8, 10, 9, 8),
    ("I kept polishing the title because the title couldn't tell me the idea was thin.", 8, 9, 9, 8, 10),
    ("I answered everyone else's messages instantly so I'd look too busy to be asked about this.", 9, 8, 10, 9, 9),
    ("I made a color-coded plan, felt the relief of finishing something, and mistook that for starting.", 8, 8, 9, 9, 9),
    ("I kept the tab open like a shrine: as long as it was open, I could call it 'in progress.'", 8, 9, 8, 9, 9),
    ("I finished it twice in the shower and never once at my desk.", 8, 9, 8, 9, 10),
    ("I did the easy ninety percent on Monday and avoided the last slide because it needs a decision I don't want to own.", 10, 7, 10, 9, 8),
    ("I kept improving the part you didn't ask for because the part you did ask for might get judged.", 9, 8, 9, 8, 9),
    ("I rehearsed explaining why it was late more carefully than I ever planned the work.", 8, 8, 10, 8, 10),
    ("I told myself I'd start after lunch, for four lunches.", 9, 7, 9, 10, 10),
    ("I was waiting for a version of me with more energy; he kept not showing up to work either.", 8, 8, 8, 9, 9),
    ("I did the task in the wrong document for two days because the right one had comments I didn't want to read.", 9, 7, 9, 8, 8),
    ("I spent the week being early to everything small so nobody would notice the one big thing sliding.", 9, 7, 9, 9, 9),
    ("Starting meant finding out whether I could actually do it, so I protected the mystery until Friday.", 8, 8, 9, 8, 10),
    ("I kept waiting to feel like the kind of person who had already started.", 7, 8, 9, 9, 10),
    ("I did research until research became the place I hid from the answer.", 7, 8, 9, 8, 10),
    ("I protected my Friday evening so well that Monday inherited the whole job, plus interest.", 8, 7, 8, 9, 9),
    ("I honestly thought panic would do better work than I would, so I outsourced it to tonight.", 8, 8, 9, 8, 10),
    ("I kept saying 'tomorrow me' like he was a colleague with a lighter calendar.", 7, 8, 8, 9, 10),
    ("I set five reminders and snoozed them with the confidence of a man defusing bombs.", 8, 7, 8, 8, 10),
    ("I cleared my desk, renamed the files, and made tea: a full warm-up for a race I never entered.", 8, 7, 8, 9, 9),
    ("I spent longer choosing the font for this apology than the document would have taken.", 8, 8, 7, 7, 10),
    ("I hid from one email so successfully that it became a deadline.", 8, 8, 8, 8, 10),
    ("Every day I chose the smaller embarrassment of 'almost done' over the bigger one of being judged.", 9, 7, 10, 9, 9),
    ("I opened the file every morning to prove I hadn't forgotten it, then closed it to prove I was still in control.", 8, 7, 9, 8, 8),
    ("I treated the deadline like a suggestion from a past version of me I no longer respect.", 7, 7, 8, 8, 10),
]

# Brief order as weights; shorter lines win exact ties (the contest
# tie-break also prefers fewer bytes).
WEIGHTS = (5, 4, 3, 2, 1)


def score(candidate):
    line, *marks = candidate
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def pick():
    for line, *_ in CANDIDATES:
        assert line.strip() == line and "\n" not in line
        assert 1 <= len(line) <= 280, line
    return min(CANDIDATES, key=lambda c: (-score(c), len(c[0].encode())))[0]


def main():
    line = pick()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
