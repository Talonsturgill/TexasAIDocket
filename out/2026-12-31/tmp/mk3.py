import json,re
O='https://www.txcourts.gov/media/1463808/269092.pdf';L='https://legaldesire.com/ai-court-filings-rules-california-texas-tenth-circuit-1-january-2027/'
S='out/2026-12-31/tmp/src/'
F={O:S+'rule13.txt',L:S+'ai-court-filings-rules-california-texas-tenth-circuit-1-janu_b8d9f4dd.txt'}
n=lambda t:re.sub(r'\s+','',t.replace('’',"'").replace('“','"').replace('”','"'))
C=[
("From January 1st, 2027 an amended Rule 13 governs what signing a Texas civil court filing means.",O,"contains the final version of the amended rule, effective January 1, 2027."),
("The Supreme Court of Texas gave final approval on December 4th, 2026.",O,"Date: December 4, 2026."),
("By signing, the signer tells the court they verified the filing and that its legal citations, quotations and holdings are not fabricated.",O,"verified its accuracy, including that the legal citations, quotations, and holdings are not fabricated"),
("The signer may instead have made sure another attorney verified it.",O,"ensured another attorney verified its accuracy"),
("The rule covers people with no lawyer. They sign their own filings.",O,"if the party is self-represented, by the party."),
("The court's comment says it reinforces the duty of attorneys and self-represented parties to verify what they file.",O,"reinforce the obligation of attorneys and self-represented parties to verify the accuracy of documents filed with the court."),
("The court's comment says the duty was adopted principally over improper use of AI in filings, which raises the risk of fabricated authorities.",O,"adopted principally to address concerns about the improper use of artificial intelligence in filings, which increases the risk of fabricated authorities, quotations, and holdings appearing in court filings."),
("Checking is required whether or not AI was used.",O,"Verifying a filing for accuracy is important, regardless of whether artificial intelligence was used."),
("Sanctions run from a reprimand to contempt, a struck filing, dismissal, costs or attorney's fees.",O,"Available sanctions may include reprimand, contempt, striking of the filing in whole or in part, dismissal of proceedings, costs, or attorney’s fees."),
("The signer gets notice and a reasonable chance to respond first.",O,"after providing the signer with notice and a reasonable opportunity to respond."),
("Any sanction must fit the violation.",O,"Any sanction must be proportionate to the violation found."),
("Courts must presume a filing is made in good faith.",O,"A court must presume that pleadings, motions, and other papers are filed in good faith."),
("The appeals version also covers citations to the case record.",O,"including that the legal citations, quotations, holdings, and record citations are not fabricated"),
("Texas asks a person to vouch for every citation whether AI was used or not. California asks lawyers to say when they used generative AI.",L,"Texas and the Tenth Circuit want a person to vouch for every citation, whether AI was used or not."),
("A Texas filing needs proof of checking and no statement about AI.",L,"A Texas or Tenth Circuit filing needs proof of checking, but no statement about AI."),
]
for c,u,q in C: assert n(q) in n(open(F[u]).read()),q
p=dict(edition_id='velocity-2027-01-01-3',take='',story=dict(stakes=['money'],who="Texans who go to civil court, above all those who file without a lawyer, since a made up citation can now cost the signer court costs, attorney's fees or the case.",source_date='2026-12-29'),
claims=[dict(id=f'c{i}',claim=c,source=u,quote=q) for i,(c,u,q) in enumerate(C,1)],
cut=["How many Texas filings have carried fabricated citations: no count was read in a source today.","Any named Texas case or sanctioned lawyer: none was read today, so the pictures show no real person or case.","That the rule bans AI or makes anyone disclose it: it does neither.","That a sanction is automatic: a court may impose one after notice and a chance to respond, and lesser sanctions come first or the order explains why not.","A fixed fine: the rule names no dollar amount.","The repeal date of Rule 57: the order's header and the rest of it do not settle it, and the story does not need it."])
json.dump(p,open('out/velocity/2027-01-01/3/claims.json','w'),indent=1,ensure_ascii=False)
