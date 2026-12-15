#!/usr/bin/env python3
"""Mechanical fact-check: original vs curated. Flags anything the curator
dropped, added or altered. Exit 1 if hard failures. The agent still reads the diff."""
import re,sys
a,b=[open(p).read() for p in sys.argv[1:3]]
def split(t):
    m=re.match(r'^---\n(.*?)\n---\n(.*)$',t,re.S)
    return (m.group(1),m.group(2)) if m else ("",t)
fa,ba=split(a); fb,bb=split(b)
hard=[];soft=[]
strip=lambda f:[l for l in f.splitlines() if not l.startswith("excerpt:")]
if strip(fa)!=strip(fb): hard.append("front matter changed (outside excerpt)")
def s(rx,t,flags=0): return set(re.findall(rx,t,flags))
checks={
 "links":r'\]\(([^)]+)\)|https?://[^\s)"\'>]+',
 "code blocks":r'```.*?```',
 "liquid/html tags":r'{%.*?%}|{{.*?}}|<[a-z][^>]*>',
 "numbers":r'(?<![\w/.-])\$?\d[\d,.]*\s?(?:%|TB|GB|MB|am|pm|/month|-terabyte)?',
 "inline code":r'`[^`\n]+`',
}
for name,rx in checks.items():
    fl=re.S if name=="code blocks" else 0
    ra=s(rx,ba,fl); rb=s(rx,bb,fl)
    flat=lambda x:{i if isinstance(i,str) else "".join(i) for i in x}
    ra,rb=flat(ra)-{""},flat(rb)-{""}
    if ra-rb: (hard if name!="numbers" else soft).append(f"{name} dropped: {sorted(ra-rb)}")
    if rb-ra: hard.append(f"{name} ADDED (possible invention): {sorted(rb-ra)}")
caps=lambda t:s(r'\b[A-Z][a-zA-Z]+(?:\s[A-Z][a-zA-Z]+)*\b',re.sub(r'(^|[.!?:]\s+|\n[-*#>\s]*)\w+',' ',t))
new=caps(bb)-caps(ba)-{"I"}
if new: soft.append(f"new proper nouns (check): {sorted(new)}")
lost=caps(ba)-caps(bb)
if lost: soft.append(f"proper nouns no longer present: {sorted(lost)}")
if "\u2014" in bb: hard.append(f"em dashes: {bb.count(chr(0x2014))}")
banned=["delve","leverage","seamless","robust","journey","testament","tapestry","it's worth noting","in today's","here's the thing"]
hit=[w for w in banned if w in bb.lower()]
if hit: soft.append(f"banned phrases: {hit}")
wa,wb=len(ba.split()),len(bb.split())
print(f"words: {wa} -> {wb} ({(wb-wa)*100//max(wa,1):+d}%)")
for h in hard: print("FAIL:",h)
for x in soft: print("CHECK:",x)
if not hard and not soft: print("clean")
sys.exit(1 if hard else 0)
