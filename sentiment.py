#!/usr/bin/env python3
"""Sentiment analyzer — VADER-style rule-based scoring."""
import re, sys

POSITIVE = {"good":2,"great":3,"excellent":4,"amazing":4,"wonderful":3,"fantastic":4,"love":3,"happy":2,"best":3,"awesome":3,"beautiful":2,"brilliant":3,"perfect":4,"outstanding":4,"nice":1,"fine":1,"enjoy":2,"pleased":2,"glad":2,"superb":3}
NEGATIVE = {"bad":2,"terrible":4,"awful":4,"horrible":4,"hate":3,"worst":3,"poor":2,"ugly":2,"boring":2,"dull":2,"disappointing":3,"annoying":2,"sad":2,"angry":2,"stupid":3,"useless":3,"pathetic":3,"disgusting":4,"mediocre":2,"fails":2}
BOOSTERS = {"very":1.5,"extremely":2,"really":1.3,"absolutely":1.8,"quite":1.2,"so":1.3,"incredibly":1.8,"totally":1.5}
NEGATORS = {"not","no","never","neither","nobody","nothing","hardly","barely","scarcely"}

def analyze(text):
    words = re.findall(r'\w+', text.lower()); score = 0; word_scores = []
    negate = False
    for i, w in enumerate(words):
        if w in NEGATORS: negate = True; continue
        boost = 1.0
        if i > 0 and words[i-1] in BOOSTERS: boost = BOOSTERS[words[i-1]]
        if w in POSITIVE:
            s = POSITIVE[w] * boost * (-1 if negate else 1)
            score += s; word_scores.append((w, s))
        elif w in NEGATIVE:
            s = -NEGATIVE[w] * boost * (-1 if negate else 1)
            score += s; word_scores.append((w, s))
        if w not in NEGATORS: negate = False
    if text.endswith("!"): score *= 1.2
    if text.isupper(): score *= 1.3
    label = "positive" if score > 0.5 else "negative" if score < -0.5 else "neutral"
    return {"score": round(score, 2), "label": label, "details": word_scores}

if __name__ == "__main__":
    texts = sys.argv[1:] or ["This movie is absolutely amazing!","The food was terrible and boring",
            "It was not bad actually","Very good but not perfect","Meh, just okay I guess"]
    for t in texts:
        r = analyze(t)
        print(f"  [{r['label']:>8}] ({r['score']:+.1f}) {t}")
        if r['details']: print(f"           words: {r['details']}")
