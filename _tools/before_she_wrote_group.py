import csv,glob,re,sys,collections
W=[a for a in sys.argv[1:] if not a.startswith("-")][0]  # the folder with out/reader-*.tsv
rules=[
("no event: worry that has gone on", r"^no event: ongoing"),
("no event: plain question or sharing", r"^no event"),
("a doctor, nurse or therapist: a visit, a remark, or a visit coming", r"pediatric|paediatric|doctor|\bgp\b|nurse|health visitor|appointment|checkup|check-up|well-child|wellness visit|\bvisit (today|last)|referr|early intervention|neurolog|speech path|\bpt\b|helmet|doc band|clinic|portal|questionnaire|developmental review|ed visits|vaccin|hep b|shot today|weigh-in"),
("another baby: seen in person or online", r"friend's|friends' babies|other babies|others' babies|other parents' babies|younger baby|same-age|niece|relative's younger|only baby in|parent groups' babies|social media babies|videos of other babies|comparing|compared|people posting babies|second baby already|baby groups talk|no other baby|another baby|play dates showed|pilates class|keeps seeing (others|people|milestones)|saw others|rolling at 3 months"),
("a remark or pressure from family, partner or others", r"mother-in-law|\bmil\b|in-laws|husband|wife|partner|boyfriend|\bdad's\b|grandm|grandparents|mother (keeps|started)|sister|brother-in-law|relatives|family (keeps|noted|member)|stranger|other mums|other moms|another mum|moms and relatives|everyone says|people always|told (several|to wean)|step ?father|friend (said|told)|pregnant (friend|relative)|aunt|comments in"),
("daycare or going back to work: started, coming, or a remark from daycare", r"daycare|nursery|child ?minder|back to work|returning to work|return to work|maternity leave|nanny|school|ymca|settling-in"),
("something read or seen: online, an app, a book, a video", r"\bread\b|reading|online|tiktok|instagram|facebook|google|gemini|\bapp\b|video|scroll|reddit|article|book on|heard |nhs|cdc|milestone chart|looked up|just (found out|learned)|a book|all the rage"),
("the baby reached an age or a date: turned X months, first birthday near", r"turn(s|ed|ing)|birthday|about to turn|a week from|nearly \d|approaching (first|6)|almost a year|months? in\b|four months in|needs to upgrade|outgr|weight limit|18 month clothes|turns 1"),
("something the parent did or felt that day", r"shouted|hit and shook|let baby cry|slept through|spent all day|realized she|realised|wept|cried every day|crying because|began screen time|past couple of months guilt|looking at baby's newborn|looked at old photos|isolation|heavy painful|bed rest|months of heavy screen|could not cook|recently concluded|decided against|slept one hour|soothed baby"),
("a plan or change coming: trip, weather, move, an outing, a thing to buy", r"trip|holiday|vacation|flight|weather|heat|summer|winter|moving|just moved|wedding|aquarium|water park|cinema|easter|father's day|world cup|swim|sale|registry|kitchen|leeds|restaurant|wants|needs|planned|plans|backordered|costco|target|pool|redecor|gifted|gift"),
("the baby did something new or changed: today, this week, lately", r"baby|son|daughter|twins|he |she |tooth|teeth|meltdown|fuss|tummy|solids|pur[eé]e|rolling|sleep regression|sees white|noticed|saw |felt a|near-chok|bread|high chair|let baby|gave toy|tested|tapped|played|scared|speaker|today|yesterday|lately|week|month|started|first"),
]
rows=[]
for f in sorted(glob.glob(W+"/out/reader-*.tsv")):
    for r in csv.DictReader(open(f),delimiter="\t",quoting=csv.QUOTE_NONE):
        r["reader"]=f[-5]; rows.append(r)
cnt=collections.Counter(); per=collections.defaultdict(collections.Counter); ex=collections.defaultdict(list)
for r in rows:
    b=r["before"].lower(); g="other"
    for name,p in rules:
        if re.search(p,b): g=name; break
    r["group"]=g; cnt[g]+=1; per[g][r["reader"]]+=1; ex[g].append(r)
for g,n in cnt.most_common():
    print(n, g, [per[g][str(i)] for i in range(1,len(per[g])+2)])
if "-v" in sys.argv:
    for g in cnt:
        if g.startswith("no event"): continue
        print("\n##",g)
        for r in ex[g]: print("  ",r["before"])
with open(W+"/groups.tsv","w") as fh:
    fh.write("post_id\treader\tgroup\tbefore\tbefore_quote\n")
    for r in rows: fh.write("\t".join([r["post_id"],r["reader"],r["group"],r["before"],r["before_quote"]])+"\n")
