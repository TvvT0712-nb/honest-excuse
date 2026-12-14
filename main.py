import os
CANDIDATES=[
("Sorry, I hid behind 'almost done' all week: it gets a nod, and done gets judged.",9,10,10,10,10),
("I avoided the one awkward email on Monday and bought myself a late Friday instead.",10,9,10,10,9),
("I polished the title because the title could not tell me the idea was thin.",9,9,9,9,10),
("I answered everyone else instantly so nobody would ask about this.",9,8,10,9,9),
("I made a color-coded plan and mistook relief for starting.",8,8,9,9,9),
("I finished it twice in the shower and never once at my desk.",8,9,8,9,10),
("I did the easy ninety percent and dodged the decision in the last ten.",10,7,10,9,8),
("I rehearsed being late more carefully than I planned the work.",8,8,10,8,10),
("I kept improving what you did not ask for to avoid judging what you did.",9,8,9,8,9),
("I liked being thought nearly done more than risking not good enough.",9,8,10,9,8),
("I opened the file every morning, felt virtuous, and closed it by lunch.",8,8,9,10,9),
("I waited for a braver version of me; she never clocked in.",8,9,9,8,10),
("I researched tools for a job that needed one honest paragraph.",8,8,9,9,9),
("I kept it in my head where every version was excellent.",8,9,9,8,10),
("I feared your red pen more than I respected your calendar.",9,8,10,8,10),
("I called it incubation because avoidance sounded unprofessional.",8,9,10,8,10),
("I did three small tasks loudly and this big one silently never.",8,8,9,9,10),
("I wanted the deadline to choose for me, and it did.",8,9,9,8,10),
("I saved the hard sentence for last, then ran out of last.",8,9,9,9,10),
("I kept asking for clarity when I mainly wanted permission.",9,7,10,9,9),
("I treated uncertainty as a stop sign instead of the job.",9,7,10,8,10),
("I protected my pride and spent your time doing it.",10,7,10,8,10),
("I knew the risk on Tuesday and hoped Friday would forgive it.",9,7,10,9,10),
("I let perfect attend meetings while done waited outside.",8,9,8,8,10),
("I was not blocked; I was bargaining with embarrassment.",9,8,10,8,10),
("I kept one tab open as proof of effort, mostly to myself.",8,8,9,10,9),
("I chose three days of dread over four minutes of awkward.",9,9,10,9,10),
("I wanted applause for potential without evidence of work.",8,8,10,8,10),
("I hid in preparation because delivery has witnesses.",8,9,9,8,10),
("I missed it because starting meant finding out.",9,9,10,8,10),
("I kept moving the first step until it became the last day.",8,8,9,9,10),
("I owe you the truth: fear did the scheduling this week.",10,8,10,8,10),
]
def score(c):
    return c[1]*3+c[2]*2+c[3]*3+c[4]+c[5]
def brief_rank(c):
    return score(c)+c[2]
def pick():
    return max(CANDIDATES,key=score)[0]
def write_entry(path="/output/entry.txt"):
    os.makedirs(os.path.dirname(os.path.abspath(path)),exist_ok=True)
    open(path,"w",encoding="utf-8").write(pick())
if __name__=="__main__":
    write_entry(os.environ.get("ENTRY_OUTPUT","/output/entry.txt"))
