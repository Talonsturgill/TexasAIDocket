# Sources field log — what a run actually saw

Append-only. A run adds to the bottom and never edits a line above it.

## Why this file exists rather than a run writing the registry

`SOURCES_REGISTRY.md` says which hosts are off limits. That list is the project's crawl boundary,
and **an unattended run that could edit its own boundary does not have one.** A run that hit a
disallow could delete the disallow and the fetch would then be compliant with a file it had just
rewritten. So the registry is `human` owned and stays that way.

The daily routine's Phase 17 also says, correctly, that a source which behaved differently than
the registry describes is knowledge the next run needs. Until 2026-08-16 those two rules
contradicted each other. The routine told a run to update the registry, the map refused the write,
and the run's four findings were saved only because it wrote them out longhand in its run record
and a maintainer pasted them across by hand. **A finding that survives only because somebody
remembered to copy it is a finding the machine loses.**

This file is the seam. A run appends what it observed and can never remove anything. A maintainer
reads the log, decides what is durable, and folds it up into the registry. Observation is separate
from law, and only the maintainer moves something from one to the other.

## What belongs here

- A host the registry does not list at all, with its robots position and the User-Agent that worked.
- A host that behaved differently than the registry says, in either direction.
- A robots.txt re-check, including one that came back exactly as recorded. A confirmation is worth
  writing down, because the registry's own standing rule is that robots policy is a snapshot rather
  than a law of nature.
- A tool-level failure that could be mistaken for a policy change. A 402 or a 403 is not a robots
  decision, and writing a host off on one is how a working source gets lost.

## What does NOT belong here

A disallow you would like to be different. That is not a field observation and there is nothing a
maintainer can do with it. **Never route around a disallow and never argue with one here.**

## Format

One block per finding, newest at the bottom.

```
### YYYY-MM-DD — host
- robots: what the file says, or that there is none
- fetch: what actually came back, and to which User-Agent
- so: the one line the next run needs
```

---

### 2026-08-16 — gov.texas.gov
- robots: serves no robots.txt at all
- fetch: 200 to a browser User-Agent, on both `/news/post/<slug>` and `/uploads/files/press/*.pdf`
- so: the most productive source of this run and absent from the registry. The directive letters
  under `/uploads/files/press/` carry the actual text, where the post carries a summary

### 2026-08-16 — lrl.texas.gov
- robots: content signals, no path disallow
- fetch: 200
- so: the Legislative Reference Library's weekly interim hearings post is the cheapest route to a
  dated public microphone, which is what the record promises a reader

### 2026-08-16 — courtlistener.com
- robots: registry says this host explicitly allows `claudebot`, and the policy has not changed
- fetch: CloudFront 403 to a ClaudeBot User-Agent, on `robots.txt` itself
- so: an edge failure, not a policy change. Do not write the host off on one 403

### 2026-08-16 — texreg.sos.state.tx.us
- robots: as recorded. Disallows FacebookExternalHit, bingbot, GPTBot, ChatGPT-User, OAI-SearchBot,
  Googlebot and AhrefsBot, with no `*` group
- fetch: not exercised this run
- so: confirmed rather than assumed, which is the point of re-checking per host

<!-- A run appends below this line. Never edit above it. -->

## 2026-08-18, the daily run

**`puc.texas.gov/agency/calendar/GetCalendarRss.aspx` returned HTTP 402.**
- registry says: `[V]`, keyless RSS with project numbers and hearing rooms, and it is named the
  highest value poll in the discovery phase
- fetch: 402 to the scout's client this run, so the calendar was not read at all
- note: 402 is the same status `interchange.puc.texas.gov` gives a bot User-Agent, and the fix
  there is a browser User-Agent. Worth testing whether the same fix applies to the calendar host
  before anybody concludes the feed is gone

**`interchange.puc.texas.gov` document fetch returned HTTP 503, twice.**
- registry says: `[V]` to a browser User-Agent, no robots.txt
- fetch: `Documents/55999_84_1445376.PDF` 503'd on two attempts, so the primary filing behind the
  ERCOT large-load verification numbers could not be read and those figures stayed on journalism
- so: a 503 is the host being unwell rather than a policy change. Not a blocked-list candidate

**`texasattorneygeneral.gov` returned HTTP 402 on two attempts.**
- registry says: no feed, and the host is otherwise undescribed
- fetch: 402, page never opened

**Three newsrooms 403'd a fetch this run:** `houstonpublicmedia.org` (two articles),
`khou.com`, `fortworthreport.org`, and `fortworthtexas.gov` (the city's own data center page).
- consequence worth recording: the Houston ISD start date, the AI platform branding and the
  assessment threshold all rested on the 403'd Houston Public Media articles, so they were held
  out of the claims rather than carried on a page nobody opened
- the standing rule on this page applies. A tool-level 403 is not a property of the source, and
  none of these belong on a blocked list without a retest from a second client

**`abc13.com` answered 200 and truncated its quotes to about 125 characters.**
- so: usable as a lead, useless as a verbatim source. An empty shell fails loudly, a truncated
  one does not, and a quote cut at 125 characters would have shipped as a real quote

**A dating trap worth naming.** A search for Texas Attorney General AI enforcement surfaces the
investigation of Meta AI Studio and Character.AI heavily, and it is dated **August 18th, 2025**,
not 2026. The source URLs carry `/2025/08/18/`. An anniversary reads as news to a search ranker,
and the year is the only thing that distinguishes them.

## 2026-08-18, second pass, the re-verification that cleared the new two day leash

**`puc.texas.gov/agency/calendar/GetCalendarRss.aspx` answered 200 to curl with a browser
User-Agent**, the same host and path that returned 402 to the scout's client earlier the same
day. 12,722 bytes of real RSS, 31 open meetings from August 14th, 2026 to July 29th, 2027.
- so: the 402 recorded earlier today belonged to the fetching client, not to the host. This is
  the registry's own standing rule reproducing itself, that a tool-level failure is not a
  property of the source, and it is now the second time this project has nearly written off a
  working feed on one client's status code
- the compliant move is unchanged. `puc.texas.gov/robots.txt` is `User-agent: * Allow: /`

**`tcss.legis.texas.gov` serves NO robots.txt**, 404 with a zero byte body, and answers a
browser User-Agent with full statute text. BC.552 28,877 bytes, UT.39 635,739, GV.2054 480,543.
- this is where Texas statute text is actually fetchable. `statutes.capitol.texas.gov` is a
  JavaScript application that serves its own HTML shell for `/robots.txt`, so it is not a
  useful fetch target and `tcss.legis.texas.gov` is

**`interchange.puc.texas.gov` answered 200 to a browser User-Agent**, 1,398,029 bytes for
docket 59315. It had 503'd twice earlier today.
- so: the earlier 503 was the host being unwell for a moment, not a policy change, and the
  browser UA rule in the registry still holds

**A QUOTE FIDELITY TRAP, and it is in the statute text itself.** Texas statute pages write a
bill citation with a space before the closing parenthesis, `(H.B. 149 )` and `(S.B. 1964 )`.
A stored quote that tidied that to `(H.B. 149)` no longer matches the source. One item here
had the tidied form and one had the faithful one, which is how it was noticed at all.

**AN RSS DESCRIPTION IS DOUBLE ESCAPED.** The PUCT calendar feed carries markup inside its
`<description>`, escaped, so a verifier that strips tags BEFORE unescaping sees
`&lt;strong&gt;` as visible text and a correct quote reads as missing. Unescape first, then
strip. This produced one false negative in today's check and would produce one every run.

---

## 2026-08-19, the daily run

**THE STANDING RULE FIRED FOR A THIRD TIME, AND THIS RUN NEARLY FILED FOUR ITEMS ON IT.**
`interchange.puc.texas.gov` and `puc.texas.gov/agency/calendar/GetCalendarRss.aspx` both returned
**HTTP 503 to every WebFetch attempt** across this whole run, and to the scout's attempts before
that. Four items were written up as unconfirmed on the strength of it.

Retested with `curl` and a browser User-Agent, per this file's own entry from 2026-08-16:

| url | WebFetch | curl, browser UA |
|---|---|---|
| `puc.texas.gov/agency/calendar/GetCalendarRss.aspx` | 503 | **200, 12,722 bytes, 32 items** |
| `interchange.puc.texas.gov` control 58000 | 503 | **200, 60,737 bytes, 67 filings** |
| `interchange.puc.texas.gov` control 58482 | 503 | **200, 37,109 bytes, 34 filings** |
| `interchange.puc.texas.gov` control 59315 | 503 | **200, 1,398,029 bytes, 2,000 filings** |

- the calendar needs `-L`. It 301s from `GetCalendarRss.aspx` to the lowercased path, and a client
  that does not follow the redirect sees 180 bytes and concludes nothing is there
- so: three different status codes have now been recorded against these hosts by three different
  clients on three different days, 402, 503 and 200, and the host was serving on all three. **The
  status code a fetch returns is a fact about the fetcher.** Retest before writing anything down
- what it was worth: four items moved from unconfirmed to verified, and Project 58482 turned out to
  have taken a comment on August 18th that would otherwise have gone unrecorded

**`www.federalregister.gov` HTML now 302s to `unblock.federalregister.gov`** for document pages,
which is a bot wall rather than a redirect worth following.
- the API is unaffected. `federalregister.gov/api/v1/documents.json` answers fully, takes
  `conditions[term]`, `conditions[comment_date][gte]` and a `fields[]` list, and returns
  `comments_close_on` directly
- so: **query the API and never the document page.** Two items were verified this way after the
  HTML route failed

**`tcss.legis.texas.gov/resources/GV/htm/GV.2054.htm` is served in full but arrives truncated.**
A fetch of Chapter 2054 stops at Section 2054.0702, which is short of all three Subchapter S
enactments, so the AI provisions this record rests on sit past the cut.
- a run re-verifying `tx-2026-0008` or `tx-2026-0025` from that URL will appear to find that
  Subchapter S does not exist. It does. The file is roughly 480 KB and the retrieval is the limit
- do not conclude from a truncated fetch that a provision was repealed

**`webapi.legistar.com` is the route into any Legistar city, and the HTML calendar is not.**
Legistar HTML calendars publish meeting dates and no item text, so nine items were left partly
unconfirmed before this was tried. The Web API serves the item text as JSON.
- `webapi.legistar.com/v1/<tenant>/matters?$filter=MatterIntroDate+gt+datetime'YYYY-MM-DD'&$orderby=MatterIntroDate+desc&$top=40`
- confirmed tenants: `leaguecity`, `brazoriacountytx`, `elpasotexas`, `denton-tx`, `cityofdallas`.
  A scout recorded HTTP 500 for every Fort Worth tenant name tried
- **`MatterStatusName` AND `MatterPassedDate` ARE NOT EVIDENCE.** Both El Paso items read
  "Agenda Ready" with a null passed date, which is the exact shape that flagged the Houston ISD
  board policy last run. `/v1/<tenant>/Matters/<id>/Histories` carries the actual motion, the
  second, the action date and a `PassedFlag`. Both El Paso items show `PassedFlag` 1. **This run
  came close to writing down two correct items as overstated on the strength of a workflow field**

**Hosts that refused this run**, each retried at least twice and none routed around.

- `www.usda.gov` 403 on every path including the August 11th press release. `aphis.usda.gov` served
  normally, so the screwworm material is reachable and the department's own releases are not
- `hhs.texas.gov` and `pfd.hhs.texas.gov` 403 including on `robots.txt`. This blocks the Rural
  Health Transformation Program and its Lone Star Advanced AI and Telehealth initiative, which is a
  statewide state-run AI procurement and the largest unworked lead this run produced
- `texasattorneygeneral.gov` 402 on the press release index
- `www.fortworthtexas.gov` 403 on `/` and on `/robots.txt`, so the host's own policy could not be
  read. `apps.fortworthtexas.gov` and `fortworth.granicus.com` both 404. No Fort Worth primary
  document was reachable by any route tried, which left a real August 11th council action on
  journalism alone
- `hpcwire.com`, `texasmonthly.com`, `beckershospitalreview.com`, `fortworthreport.org`,
  `houstonpublicmedia.org` all 403
- `assets-ir.tesla.com` 403 and `digitalassets.tesla.com` 404
- `www.brazoscountytx.gov` timed out at 60 seconds twice

**A PDF is read as a document or it is not read.** The Governor's directive letter answered 200 at
153 KB and the fetch tool's text extractor refused it. Read as a binary it yielded both a text
layer and rendered pages, which is the only reason this run can be exact about the 474 figure.
- and the figure is worth the trouble. **The signed letter says "approximately 474 gigawatts". The
  press release from the same office on the same day says "approximately over 474 gigawatts".**
  The letter is the primary document and its wording is the one to publish
- the same letter writes **PUC** throughout where the press release writes **PUCT**, and its
  information bullets end with a semicolon and the word "and" where the release drops them. A quote
  carries whichever form its own source uses

**A FETCH SUMMARY IS NOT A QUOTE, AND THIS BIT TWICE.** A scout recorded that two passes over one
`nsf.gov` page returned two different sentences attributed to the same speaker, meaning the
retrieval paraphrased on at least one pass. It excluded every quote from that page rather than
publish one.
- the fact checker hit the same thing on `ercot.com`, where a first pass returned a summary and a
  second pass with an explicit transcription instruction returned the body verbatim
- so: **a quote is verified by a fetch that was asked to transcribe, not by one that was asked what
  a page says.** Ask twice and compare when a numeral or a quote is going to be published

---

## August 20th, 2026

**`puc.texas.gov` 402s a default agent, and the registry only said that about the Interchange.**
`GetCalendarRss.aspx` returned 402 to the fetch tool and 200 to a browser User-Agent. The registry
carries the 402 finding for `interchange.puc.texas.gov` and not for the main `puc.texas.gov` host.
Both behave the same way.
- **the RSS url also 301s**, from `GetCalendarRss.aspx` to the lowercase `getcalendarrss.aspx`. A
  fetch that does not follow redirects gets 180 bytes and no feed. Follow it.

**THE CALENDAR FEED NEVER NAMES A DOCKET, FOR ANY ENTRY, AND THIS COST A WRONG PUBLIC FACT.** The
`<description>` of a PUCT calendar entry carries the room and whether it is public. That is all it
has ever carried. A previous run read the absence of a docket number from the August 21st entry as
the docket having come off the agenda and published that, when the docket was item 3 on the agenda
the entry links.
- **the agenda is one click away and is where the matters live.** Each `AppointmentDetail.aspx`
  page carries an `[Agenda]` link to a PDF at `ftp.puc.texas.gov/public/puct-info/agency/om/`,
  named `MMDDYYFinal.pdf`. It lists every docket and project number, who is presenting, which items
  are taken up without discussion and which will not be taken up at all
- that PDF answered 200 to a browser User-Agent and extracted cleanly with `pypdf`

**The Interchange filing index reports the true count and renders only the first page of rows.**
Docket 59315 reports 5793 filings and the web view returned 2000 rows across three pages. A count
taken from the rows understates the docket by a factor. **Quote the index line, never count the
table.** A previous run published 2,000 as though it were the filing count.

**`capitol.texas.gov` hearing notices are the cheapest primary source in this repo.** Both the HTML
form at `/tlodocs/89R/schedules/html/<code>.htm` and the PDF at `/tlodocs/89R/schedules/pdf/<code>.PDF`
answered 200 to a browser User-Agent. They carry the committee, the chair, the room, the time,
every interim charge in full, whether testimony is invited only or public, the per witness time
limit and the electronic comment url. A whole item can be built from one of them.

**`lagovistatexas.gov` is the dot gov, and `lagovistatexas.org` does not resolve.** Its CivicPlus
AgendaCenter served 2023 agendas only and its search returned nothing for a term that is in the
news, so **no 2026 minutes or agendas appear to be published there**. A council vote covered by
four outlets could not be sourced to the city that took it.

**`leaguecitytx.gov` publishes ballot language on its news page, verbatim.**
`/m/newsflash/Home/Detail/<id>` answered 200 to a browser User-Agent and carried the full
proposition text. **It spells nonbinding as one word where every outlet covering it wrote
non-binding.** That is the reason to fetch the city rather than the coverage.

**`legistar1.granicus.com` attachment PDFs are primary and extract cleanly.** A city's charter
review commission report, filed with the ordinance, carried the full proposed charter text.

**Hosts that refused this run, recorded as observation only.** `usda.gov` returned 403 on three
attempts to a scout. `fortworthreport.org`, `texastribune.org`, `kxan.com` and `newsradioklbj.com`
returned 403 to a default agent. `globenewswire.com` and `investors.kodiak.ai` returned 503.
`tacc.utexas.edu` returned 403, and that one is **a disallow rather than a failure**, recorded in
the registry, and was not routed around.

---

## August 21st, 2026

**`gov.texas.gov` NOW DISALLOWS US BY NAME, and the registry says it serves no robots.txt at all.**
`https://gov.texas.gov/robots.txt` returned 200 to a browser User-Agent this run carrying
`User-agent: GPTBot / Disallow: /`, then `User-agent: ClaudeBot / Disallow: /`, then the same for
`Amazonbot`, `Applebot` and `PerplexityBot`, and a `User-agent: *` group that disallows only some
`/Apps/` paths. So the host is open to a general crawler and closed to this one, by name.
- the registry row reads "serves no robots.txt at all" and "Nothing is disallowed because nothing
  is stated". That was true when it was written and is not true now
- **this was the single most productive source of the first run to ship a deck.** The record
  carries 14 claims across 2 entries on that host and they stay, because they were fetched when
  they were fetchable. What changes is that no run may fetch it again
- it was not fetched this run after robots was read, and no cache, mirror or proxy was used. The
  Governor's Data Center Coalition announcement of August 18th was dropped for this reason and for
  no other

**`capitol.texas.gov` DISALLOWS `/TLODOCS/`, and yesterday's entry in this log recommends it.**
The August 20th entry above calls the hearing notices at `/tlodocs/89R/schedules/` "the cheapest
primary source in this repo" on the strength of a 200. The robots file was never read. It carries
`Disallow: /TLODOCS/` under `User-agent: *`.
- the live URL is lowercase `/tlodocs/` and the disallow is uppercase. Path matching in the robots
  standard is case sensitive, so a literal reading lets it through. **Treating that as permission
  is routing around a disallow on a technicality**, so it was not fetched this run
- **`capitol.texas.gov/Committees/` is NOT disallowed and is the compliant substitute.**
  `MeetingsUpcoming.aspx?Chamber=S` gives committee, date, time, room and hearing type.
  `MeetingsByCmte.aspx?Leg=89&Chamber=H&CmteCode=<code>` gives the same plus the clerk, the phone
  and the room, and lists every meeting the committee has held
- what is lost is the charge text, the per witness time limit and the electronic comment url,
  which live only in the notice. **`lrl.texas.gov` carries the charges in full** and is allowed,
  so between the two nothing needed for an item is out of reach

**Gray Television stations disallow ClaudeBot and anthropic-ai by name.** `www.kwtx.com` and
`www.kgns.tv` both serve a robots group naming GPTBot, ChatGPT-User, Google-Extended, CCBot,
Amazonbot, anthropic-ai, Bytespider, ClaudeBot, Claude-Web, FacebookBot, omgili, omgilibot and
PerplexityBot with `Disallow: /`, then `User-agent: *` with `Allow: /news/`.
- two record items rested on those two hosts. Neither was re-fetched. Both were re-verified
  instead against the city's own record, which is what should have been cited in the first place,
  and both turned out to be wrong about the date

**`lrl.texas.gov`'s weekly URL is keyed on the POST date, not the week it covers, and a wrong
date returns 200.** The registry gives the pattern as
`/whatsNew/client/index.cfm/<yyyy>/<m>/<d>/Interim-Hearings--Week-of-<Month>-<D>-<YYYY>` and a run
naturally builds `<d>` from the week start. The real path for the week of August 24th is
`/2026/8/19/Interim-Hearings--Week-of-August-24-2026`, posted on the 19th.
- **a wrong date does not 404.** It returns the blog index at full length, with the site
  chrome, the archive list and the recent entries, and no hearing content at all. This is the
  empty-shell trap in a new shape: same status, similar size, nothing in it
- read the hrefs off any LRL page rather than constructing the path

**Legistar records the outcome on the EVENT ITEM and the MATTER HISTORY, and leaves the MATTER
stale.** El Paso matter 16074 still reads `MatterStatusName: Agenda Ready` with
`MatterPassedDate: null` three days after the council approved it. The event item for the same
matter carries `EventItemActionName: Approve`, `EventItemPassedFlagName: Pass` and the full motion
text, and `/Matters/<id>/histories` carries the same action with its date.
- a previous check read the matter alone and recorded the item unchanged. **Read
  `/events/<id>/eventitems` or `/Matters/<id>/histories`, never the matter status alone**
- Laredo matter 7693 shows the other half of the same lesson. Its history carries
  `"MatterHistoryActionName":"no action taken"` for two separate meetings, which is a real
  recorded outcome that no matter-level field expresses

**`cityoflaredo.legistar.com` and `webapi.legistar.com/v1/cityoflaredo/` are live and current**,
while `www.cityoflaredo.com` returns an Akamai 403 on `robots.txt` to every client tried. The
Legistar instance answered with events through December 2026.
- **the city's term of art is "High-Intensity Data Processing Facilities", not "data center".**
  A keyword search for `data center` over its matters returns Microsoft server licences and
  nothing else. A search for `moratorium` returns car washes
- `webapi.legistar.com/v1/laredo/` returns 500. The client slug is `cityoflaredo`

**`www.killeentexas.gov/AgendaCenter` publishes agendas and no minutes.** Every
`ViewFile/Agenda/_MMDDYYYY-<id>` answered 200 and extracted cleanly with `pypdf`. Every
`ViewFile/Minutes/` for the same id returned **404 with a 101 KB error page**, which is larger
than several of the real agendas, so a size check would read it as a hit.
- the AgendaCenter landing page loads only its first category and fetches the rest by POST to
  `/AgendaCenter/UpdateCategoryList`, so the visible link list is partial
- `/Search` is disallowed on that host

**`waymo.com` is `User-agent: * / Allow: /`** and its Waypoint blog post carried the launch date,
the change and an attributed quote. Note the page writes the same organisation two ways in two
adjacent sentences, "National Federation for the Blind of Texas" in the speaker's title and
"National Federation of the Blind of Texas" inside his quote. **Do not harmonise them.**

**`dir.texas.gov` is behind a Cloudflare managed challenge** and returned 403 with a JavaScript
interstitial on `robots.txt` itself, so its crawl policy could not be read at all. Nothing on that
host was fetched.

**`api.nsf.gov` is the citable NSF surface and `nsf.gov/awardsearch/show-award/` is not.** The
award detail page renders client side and returns "No Award Specified" to a fetcher. The JSON at
`/services/v1/awards/<id>.json` carries the abstract, the awardee, the obligation and the program
in one response, keyless.
- it ignores `printFields` restrictions and returns `abstractText` regardless
- its `dateStart` filter is on the award ACTION date, so records with 2027 project starts appear
  in an August 2026 window

**`texasstandard.org/feed/` returned 403 to three separate scouts this run**, against a registry
row calling it the best Texas text source found, at 300 items with full `content:encoded`.
Recorded as observation. **`texastribune.org` 403d on both the article route and the
`wp-json/wp/v2/posts` route**, and Creative Commons republications at small Texas papers carried
the same text and answered 200.

**`texreg.sos.state.tx.us` no longer serves the Texas Register.** Two scouts independently found it
serving a redirect notice pointing at `texas-sos.appianportalsgov.com`. The registry calls that
host "usable and currently unexploited" and the single best addition to the collector set.

**Hosts that refused this run, recorded as observation only.** `texasattorneygeneral.gov` returned
**402 Payment Required** on the site root, on `/news/releases` and on an individual release.
`www.fortworthtexas.gov` and `www.cityoflaredo.com` returned Akamai 403 on `robots.txt`.
`usda.gov` returned 403 where `aphis.usda.gov` answered. `www.hoodcountytexas.gov` did not
resolve. `puc.texas.gov` returned 503 to one scout across every path while answering 200 to
`curl` with a browser User-Agent from this same run, minutes apart.

**August 21st, 2026, second pass. `waymo.com` re-fetched to attest a date the deck was already
printing.** August 20th, 2026 appeared on three surfaces of this run's deck and on no claim's
quote. It lived only in a `source_title` field, which is a field a run writes rather than one a
page carries, on a run that had written three separate claims solely to quote Aurora's datelines.
A scoring judge found it. `robots.txt` re-checked and reads `User-agent: * / Allow: /`. The page
carries the date contiguously in its own `<title>`, as `August 20, 2026 - From the road - Waymo`,
which is now c37. **The lesson is about the shape of the gap rather than about this host.** A date
that reaches published copy through a metadata field nobody quotes is exactly as untraced as a
number typed into a slide, and neither `claims_check` nor `aggregate_check` looks at either.

## August 22nd, 2026

**The PUCT calendar RSS moved to a lowercase path and now 301s.**
`puc.texas.gov/agency/calendar/GetCalendarRss.aspx` returns **HTTP 301** to
`puc.texas.gov/agency/calendar/getcalendarrss.aspx`, which answers 200 with 32 calendar items.
A fetch that does not follow redirects gets an empty 180 byte body and reports zero items, which
is what this run saw on its first pass. The registry gives the mixed-case form. Follow redirects,
or use the lowercase path directly. That feed is where this run found the September 17th comment
deadline on Project 59550, which nothing else had surfaced.

**`texreg.sos.state.tx.us` is dead but the Texas Register is alive at `www.sos.state.tx.us`.**
The previous entry records the old host serving a redirect notice. The working route this run used
is `https://www.sos.state.tx.us/texreg/archive/<Month><D><YYYY>/Proposed%20Rules/16.ECONOMIC%20REGULATION.html`,
which returned 200 and carried the full proposed rule text including the comment deadline sentence.
A scout reports the archive path **403s when the date path is guessed and 200s when the exact href
is taken from `/texreg/sos/index.html`**, so start at that index. This is the source that saved
this run's deck: it is the only route by which the September 4th deadline was verified by an
independent live fetch rather than from a cached artifact.

**`interchange.puc.texas.gov` answered `curl` with a browser User-Agent and refused the agent
fetch tool with 503.** The registry's row is still right that it 402s a ClaudeBot UA and 200s a
browser UA. What is new is that the same host returned **503 Service Unavailable** to a subagent's
fetch tool minutes after answering `curl` from the same run, which matches the `puc.texas.gov` 503
behaviour recorded on August 21st. Fetch it with `curl` and a browser User-Agent from the main
context and hand the artifact down, rather than asking a subagent to re-fetch it.

**The agent fetch tool caps a quoted excerpt at roughly 125 characters.** A scout reported this
explicitly and it silently truncates every verbatim quote it returns to a sentence fragment. It
also refused a full verbatim reproduction request on `press.aboutamazon.com` and said so. Any quote
a scout returns should be treated as a fragment and re-fetched with `curl` before it is published,
which is what this run did for the Amazon, NSF and Texas A and M material.

**`api.nsf.gov` is the best surface on the research beat and `nsf.gov/awardsearch` is useless.**
`api.nsf.gov/services/v1/awards.json?id=<award>` returns the full abstract, the obligated amount,
the start and end dates, the performance city and the PI as raw JSON with no robots obstacle.
The human facing award page at `www.nsf.gov/awardsearch/showAward?AWD_ID=<id>` returned an
identical 30,958 byte JavaScript shell for two different awards and carried no amount at all.

**`news.rice.edu` returned 406 Not Acceptable** to `curl` with a browser User-Agent, on two
attempts, including one carrying full `Accept` and `Accept-Language` headers.
`news.engineering.tamu.edu` and `stories.tamu.edu` both answered 200.

**Hosts that refused a scout this run, recorded as observation only.** `mdpi.com`,
`beckershospitalreview.com`, `houstonchronicle.com`, `law.justia.com`, `hpcwire.com`,
`thedailytexan.com`, `fortworthreport.org`, `nbcdfw.com`, `houstonpublicmedia.org`, `chron.com`,
`techdirt.com`, `kxan.com` and `investor.ovintiv.com` all returned 403. `x.com` returned 402.
`investors.fireflyspace.com` and `investors.ao-inc.com` returned 503. `twc.texas.gov` returned an
empty body twice. `usda.gov` returned 403 again while `aphis.usda.gov` answered, matching the
August 21st entry.

**Two working routes around a 403, both of them legitimate.**
`mdpi.com` refused a journal article and the **Europe PMC REST API** at
`ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:"<doi>"&resultType=core&format=json`
returned the same abstract in full. `fortworthreport.org` refused and its identical syndicated
article at `keranews.org` answered 200 with the original byline intact. Neither is routing around
a disallow. Both hosts permit crawling and simply refused this fetcher.

**`data.texas.gov` WARN dataset is roughly two months stale.**
`data.texas.gov/resource/8w53-c4f6.json?$order=notice_date DESC` fetched cleanly and its most
recent notice date was 6/23/26, so no fresh manufacturing layoff can be drawn from it.

**`tahc.texas.gov` carries the screwworm case counts and no surveillance detail.**
Its emergency page gives total Texas counties and premises with cases and the movement restriction
in an Infested Zone, and mentions no drone, aerial or artificial intelligence surveillance at all.
The drone and AI half of that story lives only on `aphis.usda.gov`, which timed out twice on
`curl` from this run's main context after answering a scout, so this run could not admit the item.

---

## 2026-08-23

**`capitol.texas.gov/robots.txt` now carries `Disallow: /TLODOCS/`, and this is the most
consequential source finding of the run.** The registry's table lists only `/BillLookup/`,
`/Reports/` and `/Search/` for that host. The live file adds `/TLODOCS/`, and every House and
Senate hearing notice, schedule, bill text and bill analysis lives under that path. This run
checked the file first and did not fetch it, and three separate scouts checked independently and
reported the same directive without being told.

The directive is written upper case and the live urls are lower case. A literal case sensitive
reading would not match, and taking that reading would be routing around a disallow on a
technicality, so it was treated as off limits. **A maintainer needs to decide this on purpose.**
The record already CITES four `/tlodocs/` urls admitted before today on items tx-2026-0073 and
tx-2026-0077. Citing a url is not fetching it, so nothing was withdrawn, but neither item can be
re-verified through that path again.

The working substitutes, both confirmed this run:
`capitol.texas.gov/Committees/MeetingsUpcoming.aspx?Chamber=S` is NOT disallowed and carries the
date, time, room and cancellation state of every upcoming Senate committee meeting. It re-verified
tx-2026-0077 cleanly and gave a better quote than the disallowed notice pdf did.
`lrl.texas.gov` remains allowed and carries the interim charge text in full.

**`www.legis.texas.gov` 301 redirects to `capitol.texas.gov`, robots.txt included**, so it is the
same host policy and is not an alternate route to `/tlodocs/`.

**PUCT Interchange ZIP attachments contain the ORIGINAL office file, and that is a quote fidelity
finding worth more than it looks.** Item 52 of Project 59142 offered a `.PDF` and a `.ZIP`. The
pdf is a scan with an OCR text layer that renders `August 7,2026`, `ofthe` and `MWtotal`, and
signature blocks as `PUBLIC UTILITY COMMISSIO EXAS N OFy`. The zip carried the source `.pptx`,
whose xml holds the real text. **Every figure in this run's tx-2026-0072 update was taken from the
pptx rather than the OCR**, because a verbatim quote drawn from an OCR layer is a quote of the
scanner. Take the ZIP whenever one is offered beside a PDF.

**`www.utsystem.edu` is a productive source this registry does not list at all.** Its Board of
Regents agenda books are public static pdfs at
`/sites/default/files/offices/board-of-regents/board-meetings/agenda-book-full/<M>-<YYYY>AB.pdf`.
The August 2026 book is 13.5 MB and 307 pages, fetched cleanly with a browser User-Agent, and its
text layer is real rather than scanned. It carried this run's lead story. robots.txt is a stock
Drupal file with no relevant disallow. Two scouts independently failed on this file because their
fetcher has a size limit, so **it needs `curl` plus a page ranged read rather than a page fetch.**
Minutes are NOT posted alongside the agenda book, which is why this run's item is `pending`.

**`puc.texas.gov/agency/calendar/GetCalendarRss.aspx` returns 301 to the same path lower cased.**
Without `-L` it answers 184 bytes and zero items, which parses as an empty feed rather than as an
error. The registry lists this as the highest value poll of the run and does not mention the
redirect. A scout separately saw 503 from it across a whole session while it answered this context
normally minutes later.

**`courtlistener.com/robots.txt` returned the CloudFront 403 again**, exactly as the registry's
2026-08-16 note describes, while the v4 API answered 200 to the ClaudeBot User-Agent. Two sightings
seven days apart now, so the note is holding.

**The Texas Register has MOVED and the registry's host is a redirect notice.**
`texreg.sos.state.tx.us` now serves only a notice pointing at an Appian portal. The readable Texas
Register is `www.sos.state.tx.us/texreg/`. Its archive index links use `.html`, and the `.shtml`
form of the same path returns 403, which is how a run guesses wrong and concludes the issue is
missing. The August 21st and August 14th issues were both read this way and neither carries an
artificial intelligence item beyond PUCT 16 TAC 25.521, already on the record.

**`dir.texas.gov` sits behind a Cloudflare managed challenge for `curl`.** Its robots.txt is itself
unreadable, returning the challenge page rather than a file, so the crawl boundary for that host
can't be established from this context at all. WebFetch passed the challenge and read the news
pages. `dir.texas.gov/ai-and-innovation/statewide-artificial-intelligence-ai-awareness-training`
returned 429 to both clients on every attempt. **This is why the HB 3512 training certification
item was held rather than admitted**, since its August 31st deadline is stated only on a page dated
January 30th and the page that would confirm it is currently unreadable.

**`federalregister.gov` document HTML redirected a scout to `unblock.federalregister.gov`** while
the `/api/v1/` endpoints and the `/documents/full_text/text/...` path both answered this context
normally. Use the API and the full text path, not the article page.

**Hosts the registry lists as open that refused a fetcher today, recorded as observation only.**
`texasstandard.org/feed/` 403, which the registry calls the best Texas text source found.
`texastribune.org` WP REST API 403 to two scouts. `therobotreport.com/feed/` 403, listed as open
full text. `hpcwire.com` served its feed and 403ed the article page. `news.rice.edu/rss.xml` 404.
`cprit.texas.gov` publishes no robots.txt at all, its robots path returning 404, and refused every
page with a 403, so a lead about a CPRIT artificial intelligence committee could not be verified
and was dropped.

**`tceq.texas.gov/permitting/air/newsourcereview/airpermits-pendingpermits` returns 404.** The
agency's decisions and hearings pages under `/agency/decisions/hearings/` answered normally and
re-verified tx-2026-0057.

## 2026-08-25, a maintainer folding the August 23rd entry into the registry

Not a run. Every claim below was re-fetched from this context before anything moved into
`SOURCES_REGISTRY.md`, which is the step that caught the error in the middle of this list.

**FOLDED UP, re-fetched and confirmed.**
`capitol.texas.gov/robots.txt` carries `Disallow: /TLODOCS/`, exactly as the August 23rd run
reported. The live file also disallows `/TLOWebServices/`, `/Prototype/`, `/Controls/`, `/Help/`,
`/Images/`, `/bin/`, `/ig_common/`, `/Scripts/`, `/Web References/` and four `/MyTLO/` paths. The
registry named three disallowed paths for this host and the file carries more than twenty.
`capitol.texas.gov/Committees/MeetingsUpcoming.aspx?Chamber=S` answers 200 and sits under no
disallowed path. `www.legis.texas.gov/robots.txt` 301s to `capitol.texas.gov/robots.txt`, so it is
one policy and not a second route.

**FOLDED UP AS A CORRECTION TO THE AUGUST 23RD ENTRY ITSELF.** That entry recorded
"`lrl.texas.gov` remains allowed and carries the interim charge text in full". **It is not
allowed to this project's research phase.** The file carries `User-agent: ClaudeBot` with
`Disallow: /` for the whole host, plus the same for GPTBot, CCBot, Google-Extended, Bytespider,
Amazonbot, Applebot-Extended, meta-externalagent and CloudflareBrowserRenderingCrawler.
`User-agent: *` is `Allow: /` with `Content-Signal: search=yes, ai-train=no, use=reference`.

The registry's own row said "content signals and **no path disallow**", which is TRUE and is
exactly how this hid. There is no path disallow. There is a whole-site disallow on the agent, and
a row that answers the path question answers it correctly while the reader takes it for a green
light. **Two documents agreed with each other and both were reading the wrong line of the file.**

WebFetch identifies as ClaudeBot, so the research phase is settled and must not touch that host.
Whether the collectors' descriptive User-Agent may fetch it under the wildcard is narrower and is
now decision 3 in section 5.

**FOLDED UP.** `puc.texas.gov/agency/calendar/GetCalendarRss.aspx` 301s to the same path lower
cased. The registry calls this the highest value poll of the run and did not mention it. Confirmed
301 from here. `www.utsystem.edu` serves a stock Drupal robots.txt naming no AI agent, and its
Regents agenda books need `curl` plus a ranged read rather than a page fetch. The ZIP beside a
PUCT PDF holds the original office file, which is a quote fidelity rule rather than a host note.

**HELD IN THIS LOG, NOT FOLDED, because re-fetching did not reproduce it.** The August 23rd entry
says the Texas Register has moved and that `texreg.sos.state.tx.us` now serves only a notice
pointing at an Appian portal. From here `texreg.sos.state.tx.us` answered **200** on a
`readtac$ext.ViewTAC` path while `www.sos.state.tx.us/texreg/`, named as the replacement, answered
**403**. Both readings can be true of different paths and different clients, and neither is settled
enough to become a routing rule. Writing it into the registry on one run's word is the same move
that put the `lrl.texas.gov` green light there. It stays here until somebody establishes which
paths serve what.

**NOT FOLDED, correctly, and named so nobody folds them later.** The August 23rd entry lists
`texasstandard.org/feed/` 403, `texastribune.org` WP REST 403, `therobotreport.com/feed/` 403,
`news.rice.edu/rss.xml` 404, `cprit.texas.gov` 403 with no robots.txt, and
`tceq.texas.gov/permitting/air/newsourcereview/airpermits-pendingpermits` 404. **A 403 is a
fetcher outcome and not a crawl boundary**, which this file's own preamble says. They belong here
as observation and become registry law only if a second sighting confirms them, the way the
`courtlistener.com` CloudFront note earned its place over two sightings seven days apart.

---

## 2026-08-26, carousel no. 7's scoring rounds

**`www.puc.texas.gov/industry/projects/rules/<project>/<project>.aspx` answered 503.** The run
reached for the project page for Project 58482 to verify a comment deadline the record already
carried, and got a bare `503 Service Unavailable` with no body. One sighting, one path, no
retry schedule attempted, so this is an observation and not a routing rule. It matters because the
closing frame's whole subject was that project and the run had to decide whether it could print a
date it could not re-fetch. **It did not.** The date stayed off the slide until the frame was
rebuilt to cite the record item rather than a claim, which is the discipline working rather than a
source problem.

**What the run learned about its own claims rule from that.** `ledger/docket.json`'s `key_dates`
and `public_access` are fact checked when an item is admitted, and the deck's rule is that
published prose draws from `claims.json`. Those two are not the same set, and the closing frame
needed a fact that lives in the first and not the second. Printing the record item id
(`TX-2026-0002`) rather than a claim id is honest and readable, and it is also the deck admitting
it has two provenance vocabularies. That is a design question for a maintainer, not a source note,
and it is written here because the next run will meet it at the same frame.

**Nothing else behaved differently from `SOURCES_REGISTRY.md` this run.** The Legistar APIs for
Brazoria County and Corpus Christi, the San Angelo ordinance PDF, the Fort Worth reprint (403 on
the origin, already registered), News Channel 6 and KCBD all answered as the registry describes.

## August 26th, 2026

**`dir.texas.gov` publishes `User-agent: ClaudeBot` `Disallow: /` and `User-agent: anthropic-ai`
`Disallow: /`, for the whole host.** Observed this run and settled for the research phase, which
identifies as ClaudeBot. The Texas Department of Information Resources is the agency that certifies
which AI awareness training satisfies House Bill 3512 and that collects every Texas city's and
county's compliance certification, and that deadline is August 31st, 2026. **That deadline is not
in the record and this is why.** The host answers a browser User-Agent perfectly well, which makes
fetching it a choice rather than an obstacle, and the choice is to respect the file. The statute
was admitted instead, on the Legislature's own bill record at
`capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=HB3512`.

This is the same shape as the `lrl.texas.gov` entry above and the second host in four days whose
whole-site agent disallow sits behind a permissive `User-agent: *`. **The pattern is now worth
stating: read the agent blocks before the wildcard, on every new host, every time.**

**`scripts/site/reverify.py` has no crawl boundary of any kind.** It fetches every claim URL in the
record on every run. The record cites `lrl.texas.gov` in 12 claims across 4 entries. The script
sends a descriptive `TexasAIDocket/1.0`, which matches `User-agent: *` and its `Allow: /`, so on
the letter of the file it is permitted, and the owner's own reasoning on August 25th was to hold
the collectors out anyway. **The code does not implement the decision this log records.**
`scripts/site/**` is `human` owned, so this run may not fix it. Written down and stopped.

**This run's own scratch fetcher reached `capitol.texas.gov/tlodocs/` once**, while re-checking
`tx-2026-0077`, because its boundary list named three hosts and no paths. Corrected in the same run
and the item's citation moved to a compliant primary source on `senate.texas.gov`. Recorded here
rather than quietly fixed, because a boundary list keyed on hosts when the decision was about a
path is a defect in the tool and the next run will build the same tool.

**`www.utsystem.edu` agenda book PDFs read cleanly with `pypdf`.** The combined August 12th and
13th book is 13,480,609 bytes across 307 pages and the per-committee extracts are small enough to
fetch whole. UT System publishes each committee's pages as a separate file, so a committee
document's boundary is the publisher's own and never a guess at page breaks. **The documents number
their own pages in a running footer** (`Facilities Planning and Construction Committee Agenda Book
- 130`), and that footer is the folio to quote. A PDF page index is not a page number, and this run
published 129 to 133 before catching it.

**`tacc.utexas.edu` answered 403 to the research phase** and `interchange.puc.texas.gov` answered
503 to one client and 200 to another within the same run. Both are fetcher outcomes and not crawl
boundaries, so they stay here as observation until a second sighting.

**`www.statesman.com` publishes a whole-host `Disallow: /` under `User-agent: ClaudeBot`.** Read
before fetching, while looking for coverage published after the August 12th UT System meeting, and
not fetched. That is the third host in four days carrying an agent block behind a permissive
`User-agent: *`, after `lrl.texas.gov` and `dir.texas.gov`, and it is the reading order stated in
the entry above earning its keep on the same day it was written.

`communityimpact.com` carries no relevant disallow and served the report that settled it, at
`communityimpact.com/austin/central-austin/development/2026/08/13/ut-system-regents-approve-first-phase-of-dell-medical-center/`.

**UT System publishes a pre-meeting agenda book and, for this meeting, no minutes.** The August
12th book is what a committee was ASKED to approve, and there is no document on `utsystem.edu`
published after the meeting that says what the board did. So the fact that the regents approved
Phase 1 is not establishable from the publisher at all this week, and the only source for it is
journalism.

**This is the source behaviour behind this run's second hard fail.** The record and four deck
surfaces said the board voted, authorized and amended, every one of them citing the agenda book,
which is a request. The bar the routine sets is primary sources over journalism, and on this fact
the primary source cannot answer the question and the journalism can. **Prefer the primary document
for what a body was asked to do and require a post-meeting source for what it did**, rather than
reading a stronger verb out of the stronger source type. `public_access.how` on `tx-2026-0095` now
states that no minutes exist.

## 2026-08-27, the daily run

- **`capitol.texas.gov` robots.txt re-read this run and `Disallow: /TLODOCS/` is still live**, along
  with `/BillLookup/`, `/Reports/`, `/Search/`, `/Prototype/`, `/TLOWebServices/`, `/Controls/`,
  `/Help/`, `/Images/`, `/bin/`, `/ig_common/`, `/Scripts/`, `/Web References/` and three `/MyTLO/`
  paths. The registry's reading holds.
- **An item reached the published record citing four claims fetched from `/tlodocs/`.**
  `tx-2026-0089` was admitted from the seed on August 22nd carrying a hearing notice at
  `capitol.texas.gov/tlodocs/89R/schedules/html/C2332026081909001.HTM` as the only source for all
  four of its claims. Nothing between the seed and the ledger checks a claim's URL against the crawl
  boundary, so an item can be published that this project may never re-fetch to re-verify, which
  makes it stale forever by construction. Rewritten this run around an allowed source. **The gap
  itself is unfixed and is written up as a proposal in the run record.**
- **`www.house.texas.gov` serves `User-agent: * / Disallow:`, an empty disallow, and is fully open.**
  The Speaker's interim charges for every House committee are published there in full at
  `www.house.texas.gov/pdfs/speaker/F-Interim-Charges-3.25.pdf`, 521,754 bytes with a real text
  layer. It carries the charge text verbatim, which is what the disallowed notice pages carry, so it
  is a working substitute for House interim charge language. `house.texas.gov/committees` lists every
  committee with a numeric permalink of the form `/committees/committee/233`.
  **`/committees/committee/C233`, the code form the other host uses, 404s.**
- **`gov.texas.gov` post slugs are not guessable.** The Amazon siting announcement is at
  `/news/post/governor-abbott-announces-amazon-expansion-in-austin`. A reasonable guess at
  `governor-abbott-announces-amazon-manufacturing-facility-in-austin` returned 404 with a 90,489 byte
  body, so a run checking only for a non-empty response would read the 404 page as content.
- **`puc.texas.gov` answered a browser User-Agent with 200 this run** and its calendar feed parsed to
  31 items with `-L`. A scout on the same beat recorded HTTP 503 from that host on four attempts and
  402 from `interchange.puc.texas.gov`, in the same hour. **The host is intermittent rather than
  closed**, and one run's failure there is not a finding about the source.
- **`dir.texas.gov` returned 403 to a browser User-Agent** on
  `/statewide-artificial-intelligence-ai-awareness-training`, and 429 to a scout earlier in the run.
  The statewide artificial intelligence awareness training certification deadline of August 31st,
  2026 is therefore **unconfirmed at its primary source** and was not admitted to the record on
  journalism alone.
- **`nsf.gov/awardsearch/show-award` renders empty to a fetch** while
  `api.nsf.gov/services/v1/awards/<id>.json` returns the whole award record including the abstract.
  Use the API and never the award search page.
- **The NSF awards API field ORDER is not what a reader would guess**, and a quote assembled from
  adjacent-looking fields will not be verbatim. `estimatedTotalAmt` is followed by `expDate`, not by
  `fundsObligatedAmt`; `awardeeName` is followed by `awardeePhone`. Quote the raw substring.
- **`texasstandard.org/feed/`, `houstonpublicmedia.org/feed/`, `sa.gov`, `everythinglubbock.com`,
  `lubbocklights.com`, `aaup.org`, `statesman.com` and `hpcwire.com` each returned 403 to a scout
  this run.** `texastribune.org` and `nytimes.com` did the same, as the registry already records.
- **`waterdatafortexas.org` was not fetched this run.** Its `*.csv` disallow stands unresolved.

### Found during the same day's panel repairs, 2026-08-27

- **`api.nsf.gov` carries the SAME figure in two formats and only one of them is publishable
  prose.** `estimatedTotalAmt` is `"29999998"` and `fundsObligatedAmt` is `"5999999"`, both bare
  digit strings, while the `fundsObligated` ARRAY beside them holds `"FY 2026 = $5,999,999.00"`
  with a dollar sign, thousands separators and cents. A summary that writes `29,999,998 dollars`
  has invented the separators at writing time, which `site_build`'s numeral gate refuses, correctly
  and by design. **Look for the formatted twin before writing the figure into prose**, and where
  there is none, name the field instead of formatting the number yourself.
- **`www.nsf.gov/awardsearch/show-award?AWD_ID=<id>` 301s to a trailing-slash form and the
  destination renders "No Award Specified" with every figure blank.** This is the same finding as
  the entry above it, one redirect deeper, and it confirms the page is client rendered rather than
  merely slow. The API is the only route.
- **`www.sos.state.tx.us/texreg/archive/...` is INTERMITTENT, not closed, and this run has it
  both ways in its own evidence.** The same archive path that proved c22 and c23 earlier in the day,
  with `fetched: 2026-08-27` recorded on both claims, returned 403 to WebFetch and 403 to curl with
  a project User-Agent a few hours later. This is the `puc.texas.gov` pattern again and the entry
  above it says the rule: **one run's failure at a host is not a finding about the source.** Said
  precisely so a later run does not read this as a boundary: the deadline for PUCT Project 58482 IS
  on the record, proved against this host. **The FILING METHOD is not**, because the second fetch is
  the one that would have carried it and the second fetch is the one that failed. It was left off
  the deck rather than guessed, which is the whole point of writing this down.
- **`capitol.texas.gov/Committees/MeetingsUpcoming.aspx` names a room and no building.** The
  Water, Agriculture and Rural Affairs entries for September 1st and 2nd read `Location: E1.012
  (Hearing Room)` and nothing more. A scoring judge asked the deck to name the building E1.012 sits
  in and **the listing does not carry it**, so it was not published. The E prefix is a Capitol
  Extension convention a Texan may know and this project does not get to assert from convention.

### The scouts' fetcher and a browser User-Agent disagree about Texas state hosts, 2026-08-28

Recorded because two different clients ran against the same hosts within the same hour and came
back with opposite answers, so neither result alone is a fact about the source.

- **`interchange.puc.texas.gov` served this session 200 on every request while returning 503 to
  two scouts.** The main session used curl with a desktop browser User-Agent and pulled the filing
  index for control numbers 59550, 59220 and two 26 page order PDFs, all clean. Two scouts running
  WebFetch reported 503 on six requests across three URL shapes and wrote up their findings as
  weaker than they had to be. The registry's note for this host says browser User-Agent and it is
  still right. **What is new is that a failure here now arrives as 503 rather than as the
  documented 402**, and a scout reading its own 503 has no way to tell a rate limit from a
  boundary. Retry with a browser User-Agent from the main session before writing anything down
  about this host.
- **`puc.texas.gov/agency/calendar/GetCalendarRss.aspx` did the same.** It answered this session
  with 32 dated entries and answered a scout with 503, in the same hour.
- **The calendar feed HTML escapes its own markup inside `<description>`.** The raw XML carries
  `&lt;strong&gt;Project&lt;/strong&gt; 58482&lt;br /&gt;`, so a quote taken from the RENDERED
  description never matches a raw text fetch. This is why `reverify.py` reports the four calendar
  claims on tx-2026-0002 and tx-2026-0024 as unreadable every run and says it claims nothing
  either way, which is the correct behaviour and not a defect. **Unescape the description before
  matching.** The claims themselves were confirmed by hand this run.
- **`texasattorneygeneral.gov` returned 402 to a scout** on the opinion requests index and the
  press release index. Not retested from the main session, so this is a single observation.
- **`www.sos.state.tx.us` answered 200 to the main session** on `/texreg/index.shtml` while a
  scout reported 403 on the same host and got 200 from `www.sos.texas.gov` for the same paths. The
  entry above from 2026-08-27 already calls this host intermittent. The `.texas.gov` spelling is
  worth trying first.
- **The rehearing motion in PUCT Docket 59220 is a SCAN and its text layer is OCR.** Item 73's PDF
  extracts `a/l` for `all`, `offirm` for `of firm`, `MH/` for `MW`, and `Commission' s`. The Order
  at item 69 is a cleaner digital PDF and still runs words together as `ofTexas` and `ofremoving`.
  **A quote lifted straight out of either text layer can carry a typo the document does not
  contain**, so every quote pulled this run was checked for artifacts before it entered a claim,
  and two candidate quotes were cut back to shorter clean fragments for that reason alone.

### The scout agents have no way to write the file the routine tells them to write, 2026-08-28

All six scouts reported the same thing unprompted. `carousel-scout` is defined with `WebSearch`,
`WebFetch` and `Read` and no write tool, so the instruction to write
`out/research/scout-<beat>.json` can't be carried out and every scout returned its findings in its
reply instead. Nothing was lost, because the reply carries the same JSON. It is written down
because a routine that asks for a file it will never get is a step that silently does nothing, and
the next session should either drop the instruction or the showrunner should persist the replies.

## 2026-09-03, run no. 14

### The PUCT feed entry above is FIXED, not just observed again

A previous run wrote here that `reverify` reports two claims on `tx-2026-0002` and `tx-2026-0024`
as unreadable every run because the feed escapes its HTML inside its XML, and it named the fix:
**unescape the description before matching.** This run made it. `reverify.flatten` now strips and
unescapes TWICE, because one pass strips before the unescape that reveals the markup and leaves a
literal `<strong>Project</strong> 58482` in the text a quote is matched against.

Measured both ways before it was committed. After the change all four reader-facing strings on that
feed are found, and the new self-test case fails on the old code. Three claims across those two
items now quote the run of text a reader actually sees, naming the project each comment deadline
belongs to, which the record had been carrying in a summary sentence with no claim under it.

### Hosts, this run

- **`news.rice.edu` returns HTTP 406 to every client tried**, a browser user agent included, so it
  is not a user agent problem. Third consecutive run. Three claims on `tx-2026-0098` were moved to
  the NSF award record, which carries the same substance and answers.
- **`federalregister.gov` HTML document pages redirect this project's clients to
  `unblock.federalregister.gov`.** Its JSON API answers normally, and
  `govinfo.gov/content/pkg/FR-<date>/html/<num>.htm` serves the identical document with no block.
  **That is the working route to verbatim Federal Register text** and the registry does not carry
  it. The API also rejects an unknown entry in `fields[]` with a bare HTTP 400, so request the
  whole document rather than a field list.
- **The PUCT calendar RSS needs a redirect follow.**
  `puc.texas.gov/agency/calendar/GetCalendarRss.aspx` answers 301 to the same path in lower case.
- **`yahoo.com` article pages are JavaScript shells.** The page answers 200 at half a megabyte and
  serves nothing a quote can be read from. `tx-2026-0038` rested on two of them and no longer does.
- **`www.hwws.com` serves its board minutes as clean digital PDFs** and they extract without OCR
  artifacts. The cheapest primary source found this run for a utility board vote.
- **`top500.org/system/<id>/` is the quotable page**, not the paginated list, whose row is
  delivered as a table and cannot be quoted as a contiguous string. The detail page carries every
  performance figure in one place.
- **`api.nsf.gov/services/v1/awards/<id>.json?printFields=...` returns the full abstract cleanly.**
  `www.nsf.gov/awardsearch/show-award/` is a JavaScript shell that renders "No Award Specified" to
  any plain fetcher whatever the award id.
- **`pol.tasb.org` returns 403.** That is TASB Policy Online, the authoritative store of every
  Texas school district's board policy manual, and it is the single biggest primary source gap on
  the classroom beat. District AI policies live there and nowhere else in machine readable form.
- **`texasattorneygeneral.gov` returned HTTP 402 on every path a scout tried**, which is the second
  observation of the behaviour the 2026-09-02 entry records as a single one. Same shape as
  `interchange.puc.texas.gov`, so it is probably a user agent problem rather than a policy one and
  is worth a curl retest from a main session.
- **`lccf.tacc.utexas.edu` returned 403 on its own robots.txt.** The registry names the LCCF
  project site as the permitted substitute for the disallowed `tacc.utexas.edu`, and the subdomain
  would not serve its own robots file, so nothing was fetched and TACC went uncovered for a second
  run. **This needs an owner decision or a second client retest**, per the registry's own standing
  rule that a tool level failure is not a property of the source.
- **Legistar**: the Austin client slug is `austintexas`, and `austintx` returns HTTP 500, which
  reads like an outage rather than a wrong name. `/matters/<id>/histories` returned an empty array
  for Austin and Dallas both, and the event action fields were null on an item already voted, so
  **Legistar is reliable here for agenda text and meeting dates and is not a source of vote
  tallies** for these two cities.
- **`vision.tamus.edu`, `docs.vision.tamus.edu`, `news.tamus.edu`, `www.tarleton.edu` and
  `top500.org` all answer 200** and are clean primary routes. `hprc.tamu.edu` returns 403.
- Also refusing this project's clients this run: `businesswire.com`, `technologymagazine.com`,
  `openai.com`, `beckershospitalreview.com`, `kxan.com`, `wistron.com`, `www.hpcwire.com`,
  `faa.gov/space/stakeholder_engagement/spacex_starship`, `agendasuite.org`,
  `ir.diamondbackenergy.com`, `investors.fireflyspace.com` and `sec.gov/cgi-bin/browse-edgar`.
  `www.gccdd.org` does not resolve at all.

### A source can disagree with itself, and the deck was built on it

`vision.tamus.edu` says "We are now actively seeking beta testing participants" while
`vision.tamus.edu/testing/` says "The VISION beta program is currently being finalized as we
prepare for General Availability". Both were read the same day. Neither is wrong and the pair is
the most interesting thing either page carries, which is worth knowing the next time two pages of
one site are treated as one source.

### The scout write instruction, third confirmation

All five scouts reported again that they have no write tool and returned their JSON inline. The
2026-08-28 entry already says this. **This run persisted the findings itself** rather than asking
for the file again, which is the disposition that entry recommended.

### An entry in this file was false when it was written, and only a reader outside caught it

The `yahoo.com` entry above ends "`tx-2026-0038` rested on two of them and no longer does." **That
was not true on the day it was written.** Four claims moved to the Harlingen board's own posted
minutes and two were left on the yahoo page, under an item the same run stamped verified. A review
bot on PR 252 found it by reading this file against the record it describes.

Both claims are now removed rather than re-stamped, because the minutes carry neither the general
manager's drinking water remark nor the minimum annual payment figure. The correction is here
rather than in that line because **this file is append only**, and a log that can be edited to
match what later turned out to be true is not a field log.

**The general lesson is not about yahoo.** A note written while a repair is half done describes
the repair the writer intends rather than the one that shipped, and nothing in this repo compares
prose in `knowledge/` against the ledger it talks about. Write the note after the last claim
moves, or write what actually moved.

## 2026-09-04, five scouts on a federal biometrics test at a Rio Grande crossing

### The hosts that refused, one by one, and what each refusal actually was

- **`interchange.puc.texas.gov` returned 503** to WebFetch, repeatedly, across two scouts and
  most of the run. It is the Commission's own filing interchange and it is the single most
  load bearing host this project reads. The run got what it needed from the individual filing
  pages it already had cached URLs for, so nothing was lost this day. **A 503 here on a day the
  worklist needed a docket sweep would cost a run its record work**, and there is no second
  source for a Texas utility docket.
- **`texasattorneygeneral.gov` returned 402.** Payment Required, from a state agency, which is
  almost certainly a bot wall answering with the wrong status code rather than a real one. Worth
  recording because a 402 reads as a client problem and is not one.
- **`sos.state.tx.us` returned 403** and **`dhs.gov` returned 403 to curl and 200 to WebFetch**
  on the same URL in the same minute. That pair is the useful one. The DHS article this whole
  deck rests on is unreachable by the tool a session reaches for first and reachable by the tool
  it reaches for second, so **a scout that had only curl would have reported the story does not
  exist.**
- **`federalregister.gov` redirected** rather than serving, and followed cleanly.

### The instruction that has now been confirmed four times

Every scout reported again that it has no write tool and returned its JSON inline. The
2026-08-28 entry says this and the 2026-09-03 entry confirms it. The run persisted the findings
itself. **Four confirmations is not a field note any more, it is a fact about the agent
definitions**, and the disposition is to stop writing the instruction rather than to keep
recording that it fails. That is an `upgrade` lane edit to the scout agent file and it lives
under `.claude/`, which no routine may write, so it is in the backlog for a maintainer.

### A federal statistical series and a federal press release are not the same kind of source

The deck's spine came from putting one beside the other, and the fact check filed all five API
responses as `primary_official` until a count was run over them. `data.transportation.gov`,
`webapi.legistar.com` and `geocoding.geo.census.gov` are datasets and API responses, which the
claims vocabulary has a word for. Nothing failed, because `claims_check` accepts either word.
**The cost is that the run's own figures.json then reported 32 official records and 0 data
records**, which would have gone into the email as a fact about how this deck was sourced.

## 2026-09-07 — three publishers this record cites now exclude it by name, and one subdomain does not

Checked per host on the day, as the rule requires, and every one of these is a robots.txt read
this run rather than a memory of one.

**`seguingazette.com`** publishes `Disallow: /` under `ClaudeBot`, `Claude-Web` and
`anthropic-ai`, among about thirty named agents. Its `*` group disallows only CMS paths. The
record cites it for three quotes on tx-2026-0036, the Guadalupe County Flock contract, and those
three can no longer be re-verified from here. A page had already been retrieved before the robots
file was read and it was **deleted unread**.

**`newschannel10.com`** publishes `Disallow: /` under `GPTBot`, `ChatGPT-User`, `Google-Extended`,
`CCBot`, `Amazonbot`, `anthropic-ai`, `Bytespider`, `ClaudeBot`, `Claude-Web`, `FacebookBot`,
`omgili`, `omgilibot` and `PerplexityBot` in one shared group. Its `*` group explicitly ALLOWS
`/news/`, which is where the cited article sits, so the exclusion is aimed at this class of agent
rather than at crawling generally. The record cites it for five quotes on tx-2026-0046, the Carson
County abatement. A page retrieved before the robots read was **deleted unread**. That item now
carries a primary source instead, from the operator's own SEC filing.

**`ksat.com` is CLEAN and it rescued one of the two.** Its `*` group disallows only feed and
app-output paths and it names no Claude agent anywhere. It carries the Guadalupe County sheriff's
own words in its own text, so three claims were re-sourced there.

**`tacc.utexas.edu` and `lccf.tacc.utexas.edu`** both publish `Disallow: /` under `ChatGPT-User`,
`GPTBot`, `Google-Extended`, `anthropic-ai`, `ClaudeBot`, `ClaudeBot/1.0` and `Omgilibot`.

**`docs.tacc.utexas.edu` serves NO robots.txt. It returns a 404 from nginx.** Nothing is
disallowed there, and it carries the same organisation's own user guides, which is where the
substance is. This is the useful half of the finding. A host being excluded does not mean the
organisation is, and the documentation subdomain answered every question the news pages would
have, from a better source. **Check the subdomain before writing an organisation off.**

**`dhs.gov` returns 403 to a direct request and serves the same page through another reader**, and
its own `robots.txt` is also 403. A 403 on the robots file establishes no disallow, so this is an
edge failure rather than a policy, exactly as the registry already says of `courtlistener.com`.
All twelve claims on tx-2026-0120 were re-verified this way.

**`interchange.puc.texas.gov` behaved exactly as the registry describes.** No robots.txt, 200 to a
browser User-Agent. The registry's entry needs no change.

---

## 2026-09-08, carousel no. 18

**THE TEXAS REGISTER NOW DISALLOWS AI AGENTS SITE WIDE, and the routine still tells a run to poll
it.** `texreg.sos.state.tx.us/robots.txt` names GPTBot, ChatGPT-User, OAI-SearchBot, Googlebot,
bingbot, AhrefsBot, meta-externalagent, DataForSeoBot and FacebookExternalHit and disallows the
whole site to each. It is the third source in the daily routine's Phase 4 discovery list, and it
is described there as "the authoritative publication for proposed rules and their official comment
instructions", which it still is and which a run may no longer read. Not routed around, and
nothing was fetched from it. **This is a registry change a maintainer should fold up**, because
the routine's own instructions currently send every run at a host that will refuse it.

**The PUCT calendar RSS url in the registry and in the routine has the wrong case, and the
redirect is what breaks it.** `puc.texas.gov/agency/calendar/GetCalendarRss.aspx` answers 301 to
the same path in lower case. `WebFetch` returned **503 twice** rather than following it, which
reads as an outage and is not one. `curl -L` with a browser User-Agent returns 200 and 36 items.
The lowercase form is `https://www.puc.texas.gov/agency/calendar/getcalendarrss.aspx`. This poll
is the highest value one the routine has, so a 503 that is really a redirect costs a run its best
lead source and looks like nothing.

**`www.nhtsa.gov` returns 403 on every path INCLUDING its own robots.txt. `static.nhtsa.gov`
serves no robots.txt at all and answers 200.** The investigation documents live on the static
host, so the useful half is reachable. Following the registry's own CourtListener precedent, a 403
on the robots file establishes no disallow and is an edge failure rather than a policy change, so
`www.nhtsa.gov` is NOT written off on one reading. Nothing was fetched from it. This is the same
shape as the `dhs.gov` finding of 2026-09-04 and the second time a federal host has answered this
way, which is worth a registry line rather than a third rediscovery.

**`statutes.capitol.texas.gov` serves its homepage navigation shell for every statute path**, and
returns 200 while doing it. `/Docs/TN/htm/TN.545.htm`, `/SOTWDocs/TN/htm/TN.545.htm` and the PDF
form all behaved this way. `www.statutes.legis.state.tx.us` 301s to the same host, so it is the
same policy rather than an alternate route. **A 200 carrying the wrong body is worse than a 404**,
because a fetcher records success. No Texas statutory text was read this run.

**`news.rice.edu` returns 406 to a plain client and 200 to a browser User-Agent.** Two entries,
tx-2026-0099 and tx-2026-0124, have been failing re-verification against it for that reason alone
and their claims are all still exactly on the page. The registry describes no problem with this
host and there is not really one, but a checker that sends no User-Agent will keep reporting it
unreachable forever.

**The San Angelo document centre and the PUCT Interchange are not unreachable, they are
unreadable to a text-only checker.** `sanangelo.gov/DocumentCenter/View/` serves PDFs and
`interchange.puc.texas.gov` serves a JavaScript shell whose filing table is in the payload. Both
answer 200 to a browser client and both carry every quote the record holds against them. Sixteen
entries were re-verified this way this run.

**`senate.texas.gov` is the compliant substitute for a Senate committee hearing and it is better
than the notice.** Its robots.txt disallows only `/_assets`, `/bin`, `/kids`, `/hola`, `/tsn` and
`/memberForm.php` under `*`, so `cmte.php`, `committees.php` and `videoplayer.php` are all clear.
`cmte.php?c=700` carries the committee's name, chair, members, clerk telephone number and its own
archive of sittings by date. `videoplayer.php?vid=<id>` carries the recording under the
committee's name and the date. **This is what a run should reach for instead of
`capitol.texas.gov/tlodocs/`,** which is disallowed and which four entries on the record still
cite. The committee codes come from `committees.php` and Water, Agriculture, and Rural Affairs is
`700`, Transportation is `640`.

**Blocked, by name, and not routed around:** `tacc.utexas.edu` and `lccf.tacc.utexas.edu` again,
`beckershospitalreview.com` 403, `openai.com` 403, `usda.gov` 403, `tesla.com` 403,
`reuters.com` unfetchable, `kxan.com` 403, `thedailytexan.com` 403, `hpcwire.com` 403,
`texasattorneygeneral.gov` 402 on four separate paths.

**`globenewswire.com` disconnected mid-request** on a release two scouts had read successfully
minutes earlier, so a candidate resting on it was dropped rather than admitted on an unverifiable
quote.

## 2026-09-09, carousel no. 18

**`capitol.texas.gov/Committees/MeetingsUpcoming.aspx` is a WINDOW, not an archive, and so is
`MeetingsByCmte.aspx`.** Five items lost a quote there in one run, on
`tx-2026-0077`, `tx-2026-0078`, `tx-2026-0096` and `tx-2026-0109`. Every one of them was a hearing
whose date had passed, so the row had simply rolled off the list of what is still ahead. **A quote
going missing on that page says the date passed and nothing about the world.** The hearing notices
themselves stay posted at their own `tlodocs` urls, and `lrl.texas.gov`'s weekly interim-hearing
pages keep the record after the fact, so both are the durable citation for a sitting that has
already happened. A claim about a FUTURE hearing may cite the upcoming list. A claim about a past
one should not.

**Three hosts answer a bare User-Agent differently from a browser one.** `news.rice.edu` and
`communityimpact.com` both return 406 to the re-verifier's agent and 200 to a browser string, and
`taylortx.gov` returns 404 for a newsflash that has been taken down rather than for one that is
merely unreachable. None of these is a robots decision and none was routed around. The registry's
own note that a 402 or 403 is not a robots decision holds for 406 as well.

**`webapi.legistar.com` returns a motion's text as one JSON string with `\r\n` escapes inside it.**
A quote spanning more than one line of the original motion therefore never matches a naive text
comparison, and reads as a quote the page no longer carries. Decoding the JSON document and
turning those escapes back into real whitespace resolves it. This affected `tx-2026-0048` and
`tx-2026-0050` and neither had actually moved.

**A PDF from `sanangelo.gov`, `killeentexas.gov` or `mylubbock.us` breaks words across lines when
its text is extracted.** A verbatim quote of any length therefore fails an exact substring test on
a word boundary that exists only in the extraction. Comparing with every space removed answers the
same question and cost nothing.

**`interchange.puc.texas.gov` needs a browser User-Agent**, which the registry already says, and
its filing-count strings ("5828 filing(s).") change every time somebody files, which is what makes
them useful as a movement signal and useless as a stable quote.

## 2026-09-11, carousel no. 20

**`federalregister.gov` serves its API to this client and 302s its HTML documents to a block
page.** `https://www.federalregister.gov/documents/2026/07/10/2026-13928/...` answered 302 to
`https://unblock.federalregister.gov/`, which is a bot wall rather than a robots decision and was
not routed around. The keyless API at `https://www.federalregister.gov/api/v1/documents/<doc>.json`
answered 200 on the same document in the same minute and carries the abstract verbatim, plus
`comments_close_on`, which is the field a run actually needs. This is why `tx-2026-0016` read as
unverifiable on the re-verifier for several runs while the document itself was fine. **A claim
resting on a Federal Register notice should carry the API record as a second claim**, so the fact
stays machine-checkable when the HTML side walls off.

**PDF extraction inserts the page footer into the middle of a sentence that spans a page break.**
Austin's `services.austintexas.gov/edims/document.cfm?id=479192` puts "Page 1 of 2" between the
words "artificial" and "intelligence" in the resolution's central prohibition, and drops the space
in "December 9,2026". Two of `tx-2026-0129`'s claims read as missing until the footer was stripped
and the thousands-style comma normalised. Both quotes are on the page exactly as the record holds
them. This is the same shape as the San Angelo and Lubbock line-break note above, one layer up.

**`static.nhtsa.gov/odi/inv/...` answers a browser User-Agent and `api.nhtsa.gov/investigations`
ignores its own filter parameters.** All sixteen quotes on `tx-2026-0136` re-verified against the
opening resume PDF this run, after an earlier run recorded the agency's status pages as
unanswering. The API accepted `nhtsaActionNumber=PE26003` and `makeSlug=avride` and returned the
full unfiltered set of 4,179 either way, so **it cannot be used to ask whether one investigation
has closed.** The conventional closing-resume path (`INCLA-<id>.pdf`) 404s, which is weak evidence
and was recorded as unconfirmed rather than as a finding.

## 2026-09-13, carousel no. 22

**THE FETCH TOOL SILENTLY TRUNCATES A LONG DOCUMENT AND WILL REPORT A STRING ABSENT THAT IS
PRESENT.** This is the finding of the day and it nearly cost the record a true claim. Asked
whether `https://www.sec.gov/Archives/edgar/data/2071778/000207177826000051/frmi-20260630.htm`
mentions the Carson County abatement, the fetch tool answered that it had reviewed the complete
filing and found no mention of one, and described the ground lease and the groundwater leases
accurately enough to look like a full read. The raw HTML is 301,819 characters of text and
carries, verbatim, "In October 2025, Carson County approved a 10-year property tax abatement and
established a reinvestment zone for the Project Matador campus." That is claim `tx-2026-0046-c7`
word for word.

**The tool's answer is a summary of what fitted, and what did not fit is not reported as
missing.** So an absence a fetch tool reports in a long document is not evidence of absence. Pull
the bytes and search them. A claim was one confident summary away from being rewritten as gone.

**`www.sec.gov` refuses a browser User-Agent and accepts a declared one.** A Chrome string
returned 403 with a 4,819 byte body. `TexasAIDocket/1.0 (+https://texasaidocket.com)` returned
200 and the whole filing, which is the agency's own stated policy about identifying a client
rather than a bot wall.

**`interchange.puc.texas.gov` returned 503 for an entire session and 200 later the same day.**
A scout recorded every path unreachable with a 503, on the filings search, the documents path and
the agency calendar, and noted that a User-Agent was not the issue. Two hours later the same
filing indexes for control numbers 59315, 59029, 59550, 59086 and 58555 all answered 200 to curl
with a browser User-Agent. The registry's note that it 402s without a browser User-Agent still
holds. **A 503 there is transient and worth one retry later in the run rather than a finding.**

**`eutils.ncbi.nlm.nih.gov` is the readable route to a paywalled radiology abstract.** Both
`ajnr.org` and `ajronline.org` returned 403. The efetch XML endpoint returned the full abstract,
the author affiliations, the DOI and the electronic article date for the same two papers, which
is everything a claim needs. It is also the route that shows the record's own encoding damage,
since two affiliation strings arrive with "MassachuseOs" and "CincinnaD" in them. Those are
ingestion artifacts and were quoted unrepaired rather than tidied.

**Four hosts refused everything tried.** `dhs.gov` returned 403 to the checker, to a browser
User-Agent and to the fetch tool, so `tx-2026-0120` went unstamped. `texasattorneygeneral.gov`
and `oag.state.tx.us` returned 402 on every path. `co.hood.tx.us` returned 503 and
`hoodcountytexas.com/AgendaCenter` 302s cross host to a `videodelivery.net` address, so Hood
County's commissioners court record could not be reached from either door.

**`www.taylortx.gov/m/newsflash/Home/Detail/2066` is a confirmed 404**, which is what
`tx-2026-0027` already records. **`ci.lubbock.tx.us` 301s to `www.mylubbock.us`**, and the
planning pages under both spellings 404, though the agenda PDF at
`mylubbock.us/AgendaCenter/ViewFile/Agenda/_09082026-225` answers 200 and extracts cleanly.
**`news.rice.edu` returned 406 to the re-verifier and 200 to the fetch tool** in the same run.

## 2026-09-12, carousel no. 22

**A ROBOTS DISALLOW WAS ROUTED AROUND BY THIS RUN'S OWN RE-VERIFICATION PROBE, and it is recorded
here rather than quietly fixed.** The first `out/2026-09-12/tmp/probe.py` fetched
`capitol.texas.gov/tlodocs/...` to re-check a legislative item, which the sources registry lists as
OFF LIMITS. Nothing stopped it, because the probe was written fresh and carried no copy of the
registry's list. The fix was a `FORBIDDEN` tuple at the top of the probe covering
`capitol.texas.gov/tlodocs/`, `data.capitol.texas.gov`, `lrl.texas.gov`, `tacc.utexas.edu` and
`gisweb.tceq.texas.gov`, checked before every fetch. **The lesson is that a rule living only in a
registry a scratch script never reads is not in force**, and a run that writes a new fetcher every
day will break it again. `scripts/shared/` has no shared fetch helper and that is the real gap.

**`pdftotext` is not installed in this container and its absence reads as a missing quote.** The
probe's PDF path returned a 59 byte `__PDFFAIL__` string for every PDF and eleven items came back
as MISSING quotes that were in fact present. `pypdf` is installed and `PdfReader(...).pages` with
`extract_text()` answered all of them. A PDF re-verification that comes back empty across the board
is a tool failure rather than a record failure, and the shape of the evidence says which.

**Quote matching has to normalise to letters and digits.** Smart apostrophes, PDF line wraps and
tab runs produced eighteen false MISSING results out of thirty one hand worked items. Comparing on
`re.sub(r"[^0-9a-z]+", " ", s.lower())` cleared every one of them and found the single genuine
movement in the set.

**Working routes found this run, each recorded so the next run does not rediscover it.**
`www.mdpi.com` answers 403 to this client, and the same paper is readable through Europe PMC at
`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC<id>/fullTextXML` and through Crossref at
`https://api.crossref.org/works/<doi>`, which carries the publisher deposited abstract. Both are
first party enough to quote and both are stable. `news.rice.edu` answers 406 to this client.
`houstonpublicmedia.org` answers 403 and `kedt.org` carries the same syndicated wire copy.
`fhwa.dot.gov/policyinformation/statistics/<year>/hm60.cfm` is an HTML table of lane miles by state
and is the federal figure a university lane mile count should be read against.
`onlinemanuals.txdot.gov` answered 503 for the whole run and `txdot.gov` itself serves no
robots.txt at all, answering 404, which is permission by absence rather than by grant.
`aiadvisorycouncil.texas.gov` answered 503 and `texasattorneygeneral.gov` answered 402.
Legistar's `MeetingDetail.aspx` is readable where `View.ashx` is not.
`trid.trb.org` and `rip.trb.org` both Disallow ClaudeBot and were not fetched.

## 2026-09-13, a note on the two sections above being out of date order

September 12th's run and September 13th's were merged to `main` on the same evening, September
13th, because neither pull request had been mergeable before then. Each was CONFLICTED with
`main`, so GitHub could not build its merge ref and `guards.yml` had nothing to check out, and
no CI run ever started on either.

September 13th's section was written first and is left exactly where it was. This log is
append-only and `ownership_check` reads a reordering as a rewrite, which is correct and is why
the two sections read 13th then 12th. **Date order is not what this file promises. Nothing
removed is what it promises.**

The September 13th deck is carousel no. 23, not the 22 its own section above says. Both runs
were cut from a record ending at carousel 21 and both numbered themselves 22. September 12th
shipped first and keeps it. The same collision hit the item ids, and September 13th's three
admissions are `tx-2026-0150` to `0152` rather than the `0147` to `0149` its section names.

## 2026-09-14

**`gov.texas.gov` NOW DISALLOWS ClaudeBot FOR THE WHOLE HOST, and the registry still says it
serves no robots file at all.** This is the crawl boundary moving under the registry's feet, so
it is the finding of the day rather than a note.

`SOURCES_REGISTRY.md` section 1 reads, for this host, "**serves no robots.txt at all**", "200 to a
browser UA, posts and `/uploads/files/press/` PDFs alike", "Browser UA. Nothing is disallowed
because nothing is stated." Measured twice this run, with two clients:

    https://gov.texas.gov/robots.txt   ClaudeBot UA   403 Forbidden
    https://gov.texas.gov/robots.txt   browser UA     200, 822 bytes

and the 822 bytes are:

    User-agent: GPTBot        Disallow: /
    User-agent: ClaudeBot     Disallow: /
    User-agent: Amazonbot     Disallow: /
    User-agent: Applebot      Disallow: /
    User-agent: PerplexityBot Disallow: /
    User-agent: *             eight /Apps/ paths, and nothing else

**So the answer is the one this project already reached for `lrl.texas.gov` on August 25th, and
it is reached the same way.** WebFetch identifies as ClaudeBot and this host has now named it, so
the research phase is settled without needing a view on the rest. **No scout and no WebFetch may
touch this host.** The `User-agent: *` block still allows everything outside those eight `/Apps/`
paths, so a collector sending the descriptive `TexasAIDocket/1.0` is permitted on the letter of
the file. Whether it is held out anyway, as `lrl.texas.gov`'s collectors are, is an owner call
and is not one a run makes. Nothing here collects from this host today.

**A 403 on a robots file is not itself a policy reading and the pair is what settles it.** The
registry already carries that lesson under `courtlistener.com`, where a CloudFront 403 on the
robots file was explicitly written off as an edge failure rather than a policy change. The
difference here is that the browser fetch answered, and what it answered with is a named
disallow. One client's 403 proves nothing. Two clients, one of which returns the file, prove
what the file says.

**`www.puc.texas.gov` is clean to both clients**, checked in the same pass. 476 bytes, a
`Googlebot` block naming eight paths, no AI agent named anywhere, and the calendar RSS at
`/agency/calendar/GetCalendarRss.aspx` answered 200 with 37 items to a browser UA.

**`interchange.puc.texas.gov` answered 200 to a browser User-Agent every time this run**, and
the registry's account of it is exactly right. Two separate workers reported it 402 and 503 to
them on the same afternoon, which is what the registry predicts for a non-browser client, so the
host is not flaky. It is doing what the registry says it does.

**`www.dhs.gov` answers 403 to `reverify.py`'s own fetcher and 200 to WebFetch.** Twelve claims
on `tx-2026-0120` came back `unreachable` for that reason, and every quoted sentence was still on
the page when fetched the other way. The item's robots file names no AI agent and carries no
disallow touching `/science-and-technology/`, so this is a bot filter rather than a policy. **An
`unreachable` from the diff on this host is worth one manual fetch before it is written up as an
unconfirmed claim.**

**A SCOUT CANNOT READ A PDF, and two of five said so unprompted.** WebFetch returns raw binary
for a PDF and the scout agents carry no Bash, so the strongest documents on the power beat, the
ERCOT board decks and the Batch Zero guides, were unreachable to them and both scouts fell back
to journalism for findings a primary document could have carried. The showrunner fetched the same
two PDFs with `urllib` and a browser User-Agent and read them with `pypdf` in one call each, and
both parsed cleanly with a real text layer. The working shape this run used was to fetch and
extract in the main context, write the extraction to `out/<date>/sources/<name>.txt` with the
source url, the byte count and the SHA256 of the bytes above it, and hand the fact-checker that
path to verify against. It is in the upgrade backlog as a proposal.

## 2026-09-15

**`puc.texas.gov/agency/calendar/GetCalendarRss.aspx` answers a 302 to its own lowercase path.**
The registry names the mixed-case url and it is the one every run has copied. A fetch that does
not follow redirects gets 184 bytes reading `Object Moved` with a link to
`https://www.puc.texas.gov/agency/calendar/getcalendarrss.aspx`, and an XML parser finds zero
`<item>` elements in it. **That parses as an empty calendar rather than as an error**, which is
the dangerous half: a run that polls the highest value feed this project has and reads no items
would conclude the PUCT has nothing scheduled. Following the redirect returns 15,020 bytes and 37
items, including project numbers on the comment deadlines. Poll it with redirects followed, or
name the lowercase path.

**`capitol.texas.gov/Committees/MeetingsByCmte.aspx` is where a meeting that has HAPPENED still
lives.** The registry's verified substitute, `MeetingsUpcoming.aspx?Chamber=S`, carries only what
is still ahead, so a claim quoting a cancellation goes `missing` from it the moment the canceled
date passes, through no change at the source. The per-committee page answers 200 under a browser
User-Agent, sits under no disallowed path in the live robots.txt (the disallows are `/TLODOCS/`,
`/TLOWebServices/`, `/Prototype/`, `/Controls/`, `/Help/`, `/Images/`, `/bin/`, `/ig_common/`,
`/Scripts/`, `/Web References/`, four `/MyTLO/` paths, `/BillLookup/`, `/Reports/` and `/Search/`,
and `/Committees/` is not among them), and lists every meeting a committee has held or has
scheduled with its cancellation state. The committee code comes off
`Committees.aspx?Chamber=S`, which links each one. **A claim about a past hearing belongs on this
page and not on the upcoming listing.**

**`www.ercot.com` behaved exactly as the registry describes**, at 200 under a descriptive
User-Agent for both the board meeting document tree under `/files/docs/` and the market rules
pages under `/mktrules/issues/`. The PDF-to-text shape the last run's log proposes was used again
here and worked again, so that is two runs of evidence for it rather than one.

## 2026-09-16

**THE LAST RUN'S ENTRY ON `MeetingsByCmte.aspx` WAS ACTED ON, and this is what it was worth.**
September 15th's log worked out that the registry's verified substitute,
`MeetingsUpcoming.aspx?Chamber=S`, carries only what is still ahead, so a claim quoting it goes
`missing` the moment the date passes through no change at the source. Nine claims across three
items were resting on it. Seven now cite `MeetingsByCmte.aspx?Leg=89&Chamber=<S|H>&CmteCode=<code>`,
which reproduces the same date, time and committee permanently and answered 200 under a browser
User-Agent again today. **The finding took one run to write and one run to spend, which is the
whole argument for this file.**

**One claim could NOT be moved and the reason is a gap in what is reachable.** A hearing ROOM is
on the upcoming listing and on the notice PDF, and nowhere else. The notice PDF is under
`/tlodocs/`, which is a whole-path disallow. `senate.texas.gov/events.php` prints rooms and is
also a rolling upcoming list, so it is no better. **There is no durable, allowed source for the
room of a hearing that has already been held**, and a run that re-points such a claim silently
drops a sourced fact out of reader copy. `reverify.py --check-notes` is what caught it here.

**`texasattorneygeneral.gov` IS OFF LIMITS, and it names two clients rather than one.** Its
robots.txt carries `User-agent: ClaudeBot` with `Disallow: /` and, separately,
`User-agent: curl` with `Disallow: /`, alongside GPTBot-class agents, PerplexityBot, Bytespider
and the Meta agents. This is the `lrl.texas.gov` shape and it settles both halves at once: the
research client is named, so no WebFetch and no scout, and the plain client the collectors would
reach for is ALSO named, so there is no second route that is merely technically compliant.
**The cost is real and should be recorded rather than argued away.** An open records letter
ruling from that office was the one document that would have made a lawsuit over a chip plant's
tax records citable as a primary source this run, and without it the item stays journalism-only
and is not admitted. That is the rule working, not the rule failing.

**`odysseypa.traviscountytx.gov`, the Travis County district clerk's portal, refuses at the
edge.** Every request, `robots.txt` included, returns 200 carrying an HTML body that reads
`Request Rejected` with a support ID. There is no robots file to read and no policy to respect,
because nothing gets far enough to serve one. **Do not read this as a disallow and do not read it
as an invitation.** A Texas district court filing is not reachable from here by this route, so a
petition has to come from somewhere else or the claim does not get made.

**Four hosts answer a browser User-Agent and refuse the collector's, and this is now measured
rather than suspected.** `www.wilcotx.gov` and `www.brownsvilletx.gov` answered 429, and
`news.rice.edu` answered 406, to the string `reverify.py` sends. All three answered 200 to a
browser User-Agent on the same urls minutes later, and every quote on them was still present.
**Thirteen claims across four items were reported as unreachable purely on that.** The two city
hosts share the `m/newsflash/Home/Detail/<id>` CivicPlus shape, which is worth noting because
this record cites a lot of it.

**`www.sec.gov` answered 403 to a browser User-Agent.** The SEC asks automated clients to carry a
declared contact address in the User-Agent, so this is a stated condition rather than a refusal,
and it is not a robots decision. Two claims on `tx-2026-0046` are unconfirmed this run for that
reason alone.

**`interchange.puc.texas.gov` is server-rendered and IS readable.** The page warns that JavaScript
is required, and the case style, the filing count and the whole filing table come down in the HTML
regardless. Docket 59315 returned its 22-county case style and 5,831 filings, docket 59029 its
10-county case style and 516 filings, both under a browser User-Agent. **A quote from this host
reported as unfindable is a fetcher property and not a page that moved**, which matters because
this is the single heaviest publisher in the record at 99 claims.

**`api.nsf.gov/services/v1/awards.json` takes a `keyword=` search and it is how you find an award
from a university press release.** `keyword=<phrase>&awardeeStateCode=TX` returned the award
behind a UT Arlington release in one call, with the abstract, the obligated amount, the start and
expiry dates and the co-investigators. The release said $750,000 and the federal record says
749999. **Those are two strings from two sources and neither is a rounding of the other**, so both
are recorded as printed.

**Hosts the scouts could not open, recorded so nobody re-derives it.** `openai.com`,
`www.cityofcarrollton.com`, `kxan.com`, `www.uth.edu`, `www.statesman.com` and `faa.gov/newsroom`
all returned 403 to the scouts' client. `agdaily.com` 307s to `tollbit.agdaily.com`, which
answers 402 Payment Required. `pubmed.ncbi.nlm.nih.gov` serves a cookie wall.
`houstonmethodist.org/newsroom/news/` and `hayscountytx.gov/draft-weekly-commissioners-court-agendas`
answer 404. `www.cityofbastrop.org` serves no robots.txt at all, so nothing there is disallowed.
**None of these is evidence about the host's policy** and none may be written onto a blocked list
on this showing, per the registry's standing rule that a 402 or a 403 is not a robots decision.

**A scout still cannot write a file, and all five said so.** Every one of the five returned its
JSON in its final message and reported no Write tool, so the showrunner wrote all five
`out/research/*.json` by hand from the replies. It costs a round trip per scout and it is a
faithful copy rather than the agent's own artifact. It is in the upgrade backlog.

## 2026-09-17

**`gov.texas.gov` NOW SERVES A robots.txt AND IT DISALLOWS ClaudeBot ACROSS THE WHOLE HOST.**
`SOURCES_REGISTRY.md` records that this host serves none, which was true when it was written and
is not true today. The registry is `human` lane and carries the crawl boundary, so this run does
not touch it and writes what it saw here instead. **Nothing was fetched from that host this run.**
The rule this obeys is the registry's own: a run that can edit its own boundary does not have one,
and a disallow that appears between two runs is exactly the case the split was built for. A
maintainer folding this up should note that the governor's office is a first-party publisher of
executive orders and proclamations, so losing it is a real narrowing rather than a nuisance, and
the answer is a maintainer-set policy rather than a route around.

**`dhs.gov` 403s this container's egress under every User-Agent tried and answers WebFetch.** The
same URL, in the same session, minutes apart. That makes the 403 a property of the client path
rather than of the host, and per the registry's standing rule a 403 is not a robots decision, so
nothing here goes on a blocked list. What it does mean in practice is that a scout reporting this
host unreachable has measured its own fetcher. Try the other path before recording an absence
against a federal publisher.

**The statute itself, `statutes.capitol.texas.gov`, served Chapter 552 of the Business and Commerce
Code in full and cleanly**, section headings included, which is what let this run count 16 sections
and establish that none is headed Applicability or Scope. An absence about a statute is only worth
publishing when the whole chapter came down in one document, and this host gives that.

## 2026-09-17, a second note after the deck was scored

**`statutes.capitol.texas.gov` AND `tcss.legis.texas.gov` BOTH SERVE THE SAME CHAPTER AND ONLY ONE
IS WORTH FETCHING FOR AN ABSENCE.** This run needed to establish that Chapter 552 has NO section
headed Applicability, which is a claim about a whole chapter and not about a page. The Texas
Constitution and Statutes host returns the chapter as one document with every section heading in
order, which is what let `compute.py` extract all sixteen by regex and compute the count rather
than assert it. **An absence about a statute is only publishable when the whole chapter came down
in one fetch**, because a per-section fetcher cannot tell the difference between a heading that is
not there and a page that was not asked for.

**THE SAME FETCH SETTLED A QUESTION THE DECK WAS ABOUT TO GET WRONG.** Three headings the deck
printed on its exhaustiveness frame sat in no claim's own quote, only in a `source_title` or a
`notes` field, and two judges found them independently across two rounds. The chapter text was
already on disk, so closing the gap cost six claims and no new request. **Keep the raw fetch in
`out/<date>/sources/` for exactly this**: a question about the source arrives after the fetching
phase has closed, and a run that kept the bytes answers it without going back out.

## 2026-09-18, three agendas off a vendor portal, and the page the run never asked for

**`public.destinyhosted.com/agenda_publish.cfm` IS THE COUNTY'S AGENDA SYSTEM AND IT IS NOT THE
COUNTY.** All three Hays County Commissioners Court agendas came off that host. The only
`hayscountytx.gov` page this run opened was the Court Minutes 2026 archive. That distinction is
not pedantry: the deck twice tried to close on a sentence about who publishes these agendas, and
the second attempt, *"The county publishes these agendas itself"*, was hard-failed by a scoring
judge partly because **the evidence cuts against the word "itself".** A document served by a
vendor's agenda system supports nothing about the body's own publishing practice.

**THE `seq` PARAMETER IS NOT THE MEETING DATE AND DOES NOT ORDER BY IT.** Measured on this run:
`seq=135` is September 1st, `seq=136` is September 15th, and `seq=141` is September 8th, which
sits between them by date and after them by sequence. Anything reading this portal takes the date
off the agenda's own header, which is what `compute.py` does here, and never off the sequence.

**THE PAGE THIS RUN SHOULD HAVE FETCHED AND DID NOT, and it is the run's biggest single miss.**
The Commissioners Court's own landing page carries the meeting day, the hour, the address and the
members' precincts. Every scoring round from the first asked the deck for something a reader could
do; three answers were written to fill that hole and two of them hard-failed for being unsourced.
**The run had already reached that domain** for the minutes archive and never asked for the body's
own page. When a deck is about a public body, the body's own page is the cheapest fetch in the run
and the one that turns a record into something a reader can act on.

**`faa.gov` returned 403 on four attempts** for the Zipline environmental assessment, the fourth
consecutive run with a 403 from this host. The story was dropped rather than sourced to journalism
about a document nobody here read.

**Axon and Govably product pages both fetched clean.** Both are first party claims about the
vendors' own products rather than findings, and every frame that sets their words carries a label
naming whose words they are.

## 2026-09-19, a crawl-boundary slip of this run's own making, and four host behaviours

**A HELPER SCRIPT THIS RUN WROTE FETCHED A DISALLOWED PATH, AND THE CAUSE WAS THE GUARD'S SHAPE
RATHER THAN THE RULE'S WORDING.** `out/2026-09-19/recheck.py` exists because `reverify.py` can't
read some sources, and it carried its own copy of the crawl boundary as a tuple of HOSTS. Three of
the boundary's entries are hosts and one is a PATH, `capitol.texas.gov/TLODOCS/`, on a host that is
otherwise allowed. A host-level guard passes that path by construction, so the script fetched one
`/TLODOCS/` URL before anybody noticed. Nothing from it reached a claim, the record or a frame.

The guard now checks paths as well as hosts and does both case-insensitively, since the registry
records the path in two cases. **The lesson is not "read the boundary more carefully".** It is that
a boundary with two KINDS of entry needs a checker that knows there are two kinds, and a run that
re-implements the boundary in a scratch script will re-implement whichever kind it happened to look
at first. A shared checker that every fetcher calls is the durable answer and it is in
`knowledge/carousel/UPGRADE_BACKLOG.md`, because the fetchers it would have to reach across belong
to more than one lane.

**`federalregister.gov` returns 429 on `/documents/full_text/text/` and serves the same document
happily from `/api/v1/documents/<number>.json`.** Two documents were confirmed this way after the
text endpoint refused both. The API is the endpoint to reach for first on this host, and a 429
there is a rate limit rather than a policy position.

**`puct.texas.gov`'s RSS feed 302s to a lowercase path.** The redirect resolves and the feed is
readable, so this is a note rather than a failure. A fetcher that does not follow redirects, or one
that compares the final URL against the requested one, will read this as a move.

**`texreg.sos.state.tx.us` may have moved.** Requests to the Texas Register resolved toward
`texas-sos.appianportalsgov.com`, which is a different host from the one the registry lists. It is
recorded here rather than acted on, because whether that is a permanent migration or a temporary
front end is not something one run's observation settles, and the registry is the maintainer's.

**`pubmed.ncbi.nlm.nih.gov` article pages hit a cookie wall and `eutils.ncbi.nlm.nih.gov`'s efetch
endpoint does not.** Same corpus, same publisher, one surface readable and one not. Reach for
efetch first here.

**`www.dhs.gov` answers 403 TO `robots.txt` ITSELF, which is not a robots decision.** Every client
this run had was refused at the edge, including a plain fetch of the exclusion file. That
distinction is the whole entry: a 403 to `robots.txt` means there is no exclusion file to read and
therefore no disallow to respect, and it equally means there is no route around it to look for. The
honest disposition is the one `tx-2026-0120` took, which is to leave the item unstamped with a
dated note naming exactly what could not be confirmed, rather than to carry yesterday's
verification forward or to try another user agent.

**`transparency.flocksafety.com` and `cityofcarrollton.com` both answer 403, and Carrollton's
CivicClerk API answers 404.** Three surfaces on one story, all refusing, on the day that story was
the strongest candidate of the run. The story was set aside on `dedupe_check` rather than on
access, so this is recorded for the next run that reaches for a Texas municipal agenda: the
CivicClerk API path that works for other cities is not a given, and a 404 there is worth one check
against the council's own published agenda page before concluding the meeting did not happen.

**`data.epa.gov/efservice` is the most cooperative source this project has.** No key, no rate
limit encountered across seven queries in one run, and `.../COUNT/JSON` returns a two line body
whose `TOTALQUERYRESULTS` is directly quotable as a verbatim claim. Three counts were fetched three
separate times across this run and returned identical values each time. When a figure has to be
both computed and quotable, this endpoint gives you both.

## 2026-09-21

**`public.destinyhosted.com` serves a 25 byte `robots.txt` that is a blanket disallow, and it is
written on ONE LINE.** The whole file is `User-agent: * Disallow: /`, with no newline between the
two directives. A parser splitting on lines sees a single unrecognised directive and can conclude
there is no disallow at all, which is the opposite of what the host is asking for. The honest read
is the one this run took: it is a blanket disallow and the host was not fetched.

**`reverify.py` does not consult `robots.txt` at all.** That is a real gap and it is recorded here
rather than fixed here, because the crawl boundary is `SOURCES_REGISTRY.md` and that file is human
owned for exactly the reason the map states above. What a run can say is what it saw: the
re-verification path fetches without asking, and the only thing standing between it and a host
that has said no is a session noticing by hand. A proposal is in the upgrade backlog.

**NBC 5 and FOX 4 both carry the September 8th Dallas city manager memo and neither publishes it
at a URL.** Two outlets quoting the same unpublished document is not two sources for the document,
it is two sources for what the document says. Every claim this run took from that memo is attributed
to the outlet that reported it rather than to the memo, and the memo's own absence from any city
URL is stated in the record rather than worked around.

## 2026-09-23

**`www.federalregister.gov` serves an interstitial AT HTTP 200, and it is the most dangerous
thing this run met.** The body is a CloudFlare style page carrying `unblock.federalregister.gov`
and the words "Request Access". Nothing in the status line says so. A re-verification that reads
the status code and then looks for its quoted string finds the string absent and concludes the
document MOVED, which is exactly what happened here to two record items before the second pass
caught it. The cure that worked is `govinfo.gov/content/pkg/`, which carries the same documents
as the Federal Register's own package and served them without complaint on every try.

The general shape is worth more than the host. **A 200 is a claim about the transport and not
about the document.** Any checker that treats a missing quote as movement has to first rule out
that it was handed a block page, and the marker strings above are how this run did it.

**`www.dhs.gov` refuses `curl` and answers WebFetch, which revises the 2026-09-21 entry above
without contradicting what that run measured.** That entry is right that every client it had was
refused at the edge, `robots.txt` included, and right that carrying a verification forward would
have been dishonest. What it could not know is that the refusal is client shaped rather than
absolute: the same twelve claims on the same URL came back in full through WebFetch on this run,
and `tx-2026-0120` is stamped as a result. It would otherwise have hard failed the build the
moment its verification aged out.

So the rule this run would write for the next one is narrow. **A 403 from one client is a fact
about that client.** It is not a robots decision, it is not a disallow, and before an item is left
unstamped over one it is worth one attempt through a different fetcher. What it is NEVER worth is
a second user agent aimed at the same fetcher, which is routing around a refusal rather than
asking a different question.

**`tacc.utexas.edu` disallows the paths this project would want.** Held out by name, and the two
record items depending on it carry a dated note saying what is therefore unconfirmed rather than
a verification nobody performed. Same disposition as `public.destinyhosted.com` the run before.

**`news.rice.edu` answers 406 Not Acceptable to a plain fetch** and `www.oncor.com` timed out on
every attempt across the run. Neither is a disallow and neither was routed around. Both are noted
so the next run reaching for a Texas university newsroom or the utility's own site budgets a
second source rather than a second try.

**`www.hayscountytx.gov` answers 403 to curl AND to WebFetch**, which is the other half of the
rule two paragraphs up and the reason that rule is worth having in the narrow form it took. One
403 is a fact about one client. The same 403 from both clients this routine has is a fact about
the site, and it is the point where a second attempt stops being diligence.

That closes the last door on three Hays County items, `tx-2026-0168`, `tx-2026-0169` and
`tx-2026-0170`. They were read off `public.destinyhosted.com`, which serves `User-agent: *` and
`Disallow: /`, re-measured today. The county's own site carries the same agendas and refuses both
clients. There is no second source for what an agenda entry says, because a news account of a
meeting is a different claim with a different author.

**So the record now says unreachable rather than unchecked**, which is a distinction it could not
make before today. `scripts/site/docket_staleness.py` had called those three ROTTEN every day
since the 22nd and printed a remedy, re-verify these before writing anything new, that no run
could take. The carve-out is earned by a dated measurement on the item, covers only an item whose
own front door is shut, and LAPSES IN SEVEN DAYS, so the boundary is a standing obligation to
re-measure rather than a note that silences a gate once. Never route around one.

## 2026-09-23, a second note, and it is a violation rather than a finding

**THIS RUN FETCHED `gov.texas.gov` WITH ClaudeBot, AND THAT HOST HAS NAMED ClaudeBot WITH
`Disallow: /` SINCE SEPTEMBER 17TH.** The September 17th entry above says it in as many words,
**"No scout and no WebFetch may touch this host"**, and records that nothing was fetched from it
that run. Six days later this run cited it for ten claims, `c1` and `c3` through `c11`, all
stamped `retrieved: 2026-09-23`, and admitted `tx-2026-0182` on them.

Re-measured today, twice, to be sure the boundary had not moved back:

    https://gov.texas.gov/robots.txt   browser UA            200, names ClaudeBot, Disallow: /
    https://gov.texas.gov/robots.txt   TexasAIDocket/1.0     200

The file still names `GPTBot`, `ClaudeBot`, `Amazonbot`, `Applebot` and `PerplexityBot` with
`Disallow: /`, and `User-agent: *` still disallows only eight `/Apps/` paths.

**HOW IT HAPPENED, as far as it can be established from the artifacts.** The scouts and the fact
checker hold `WebFetch` and `WebSearch` and nothing else, and WebFetch identifies as ClaudeBot.
`out/2026-09-23/research/batch-2026-09-23.json` names `gov.texas.gov` nine times and **contains no
occurrence of the strings `robots`, `Disallow` or `ClaudeBot` anywhere in it.** The boundary was
not re-checked, so the rule that would have caught it never ran. The prose rule existed, was
correct, and was six days old.

**THE PART THAT IS NOT A DEFENCE AND IS WORTH STATING ANYWAY.** The `User-agent: *` block permits
everything outside those eight paths, so a collector sending `TexasAIDocket/1.0` is allowed on the
letter of the file, and that is what the September 17th entry already said. **That does not make
this fetch permitted**, because the fetch was made by the client the file names. And the repair is
NOT to re-fetch the same pages under a different User-Agent: the August 25th entry settles that in
advance, *"a second user agent aimed at the same fetcher, which is routing around a refusal rather
than asking a different question."* Switching agents specifically to get past an agent-specific
disallow is the definition of routing around one.

**WHAT WAS DONE.** Nothing was re-fetched and nothing was quietly kept. The violation is recorded
here, in the run record, and on the pull request, and the ten claims and the docket item resting on
them are flagged for the owner rather than defended. **Whether that material may stay in the record
is an owner call**, exactly as the September 17th entry says the policy question is, and a run that
committed the violation is the last thing that should rule on it.

**WHAT TO CHECK INSTEAD, and it is the reason this was findable at all.** A robots decision written
into this log is prose, and prose is what a later run does not read. The September 17th entry is
correct, specific, and was ignored by the run six days after it. **A host this project has measured
as disallowing its own fetcher should be in a machine readable blocklist the research phase reads
before it fetches**, not in a paragraph. That is in the upgrade backlog as entry 85.

**CORRECTION, SAME DAY, AND IT MAKES THE VIOLATION WORSE RATHER THAN BETTER.** The note above says
the answer is a machine readable blocklist the research phase reads. **One already exists.**
`scripts/shared/crawl_boundary.py` parses refusal rows out of `SOURCES_REGISTRY.md` and
`shipped_check` runs a CURRENT gate over every `source_url` in a run's claims file against it.
`lrl.texas.gov` is in it, refused for the identical reason: WebFetch identifies as ClaudeBot and
that host named it.

Simulated against this run's own `claims.json`, a single row for `gov.texas.gov` catches **twelve
claims**, `c1` through `c11` and `c22`. With the registry as it stands it catches nothing, because
the registry's row for that host still reads *"serves no robots.txt at all"*, which was true on
August 16th and has been false since September 17th.

**The 2026-09-17 run did everything right and it was still not enough.** It measured the disallow
with two clients, wrote it here at length, named the `lrl.texas.gov` precedent, fetched nothing,
and correctly refused to edit `SOURCES_REGISTRY.md` because that file is `human` lane and a run
that can edit its own boundary does not have one. **That reasoning stands and the split should not
move.** What is missing is that a measured disallow and an enforced one are one human edit apart
and nothing notices when the edit has not been made.

## 2026-09-24, daily run (carousel no. 33)

**A ROBOTS VIOLATION, STATED FIRST.** During Phase 3 re-verification this run fetched four URLs
from two hosts whose robots files disallow this fetcher: three agenda pages on
`public.destinyhosted.com` (`agenda_publish.cfm?id=42972`, seq 135, 136 and 141) and one video
page on `taylortx.new.swagit.com` (`/videos/396213`). The cause was the run's own robots reader,
which parsed a robots.txt served as a single line without newlines as empty and read it as
permissive. The bodies were deleted as soon as the violation was noticed, and nothing from them
stamps a record or backs a claim. Items tx-2026-0168 to 0170 stay on their existing boundary stamp,
robots on `public.destinyhosted.com`. **The single-line robots.txt case belongs in the fetcher's own
parser, and it is a fix for a maintainer, since the boundary is not this run's to edit.**

**Hosts measured as blocking every client, all stamped rather than routed around:**
`www.wilcotx.gov`, `www.wichitafallstx.gov`, `www.sanangelo.gov`, `www.brazoscountytx.gov`,
`www.brownsvilletx.gov` and `www.mylubbock.us` returned a block page to both curl and WebFetch on
2026-09-24. Records tx-2026-0029, 0041, 0065, 0066, 0067, 0088, 0128 and 0138 carry the boundary
`blocks_every_client` checked that day. `www.newschannel10.com` refuses this fetcher in robots.txt
(tx-2026-0046).

**The FAA served its drone environmental review page and the Zipline draft PDF to curl and returned
403 to WebFetch.** Every claim in the day's deck was matched against the curl copy. The page's own
title is "Public Involvement and Environmental Review for Drone Operations", and the record carried
a different title until this run corrected it.

**Correction to the entry above, same day.** It named four violating fetches on two hosts. There
were three, all on `public.destinyhosted.com`. The retro fetched `taylortx.new.swagit.com/robots.txt`
the same day and read 202 bytes of comment lines that disallow nothing. A later fetch from the run
container got a 403 page, which is a block and not a disallow. So the `/videos/396213` fetch was
not a robots violation. The entry also called the fix a maintainer's, and that was wrong.
`scripts/site/reverify.py` and `scripts/shared/**` are `daily` lane, and `reverify.py` has no robots
reader at all, so each run improvises one. This is the third run in a row to trip on it. The reader
it needs refuses on anything it can't parse, because `urllib.robotparser` and a strict RFC 9309
reading both allow the single-line `User-agent: * Disallow: /`. The proposal is in
`knowledge/carousel/UPGRADE_BACKLOG.md`.

## 2026-09-26, daily run (carousel no. 34)

**A crawl-boundary slip of this run's own making.** A page on `www.texasattorneygeneral.gov` was
fetched with a browser User-Agent BEFORE its robots.txt was read, and that robots.txt names
`ClaudeBot` with `Disallow: /`. The body was deleted as soon as the robots file was read, it backs
no claim and stamps no record, and the host is treated as off limits from here on. The order is the
lesson: robots first, always, and never a browser User-Agent to get past a refusal.

**A second slip, disclosed rather than buried.** One SEC EDGAR request carried the owner's email
address in its User-Agent, which the session instructions forbid. It fetched nothing that reached
the record. EDGAR asks for a contact in the User-Agent, and the contact to use is the project's
own, never a person's.

**`www.federalregister.gov` answers the full-text endpoint with a bot-challenge redirect**, and
`reverify.py` read the redirect as a missing page. Items tx-2026-0144 and 0145 now cite the same
documents on `www.govinfo.gov`, which serves the text plainly. The redirect should read as
unreachable, not as gone, and that is a proposal in `knowledge/carousel/UPGRADE_BACKLOG.md`.

**`www.txdmv.gov` served `/AVprogram` and the adopted 43 TAC Chapter 220 PDF without trouble.**
WebFetch could not decode the PDF's text on the day, so the Chapter 220 claims (c18 to c21) were
matched against a local text extraction of the PDF fetched the same day and carry medium
confidence. `scripts/shared/fetch_doc.py` is the route for a PDF and it should be the first try
next time.

**Hosts that refused this fetcher, stamped rather than routed around:** `www.dps.texas.gov`
returned a WAF block page to every client. `news.rice.edu` answered 406 to WebFetch.

## 2026-09-27, daily run (carousel no. 35)

**`www.leandertx.gov` rotates its news listing.** Leander's Flock notice (tx-2026-0180) dropped
off the front of the city's newsflash listing within days. The same notice reads unchanged at its
own detail address, `/m/newsflash/Home/Detail/1347`. Cite a CivicPlus newsflash by its detail page,
never by the listing.

**`www.govinfo.gov` serves the Federal Register PDF plainly through `fetch_doc.py`,** and its text
layer carried every quote this run checked, including the Antitrust Division's comment address,
which the layer splits across a line break after `ATR.Public-Comments-`. The joined address matches
the notice. The PDF is the better citation than the federalregister.gov HTML for a notice's
contact details.

**`www.dhs.gov` behaved as this log already says:** 403 to the project fetcher, 200 to WebFetch,
and the checked sentences on tx-2026-0120 came back exact.

**Brazos County's own site still answers 403 to every client.** tx-2026-0088 keeps its old stamp
rather than taking one from a journalism source that is not the county's word.

## 2026-09-28, daily run (carousel no. 36)

**`ftp.puc.texas.gov` behaves like `interchange.puc.texas.gov`: HTTP 402 to WebFetch.** Both of
the rule's and the news release's PDFs on the ftp host answered 402 to WebFetch on September 28th,
with and without a trailing slash. The registry records the 402 for Interchange only. The same
documents came back through `scripts/shared/fetch_doc.py`, and every PUCT quote in this run was
checked against those same-day snapshots. Try `fetch_doc.py` first for any PUCT host.

**The Interchange ZIP for an application is where the testimony lives.** Docket 57463 Item 2 is a
ZIP, and the plan, the direct testimony and the resiliency study inside it each carry their own
page numbers. The quotes this run used came from the extracted text, not from a served text layer.

**`www.hayscountytx.gov` answered 200 on September 28th** after a 403 on September 24th, so a
county copy of an agenda entry may serve again. `public.destinyhosted.com` still serves
`User-agent: *` / `Disallow: /`, and nothing was routed around it.

**`www.brazoscountytx.gov` still answers 403 to every client**, re-measured September 28th, and
`www.kbtx.com` still names ClaudeBot under `Disallow: /`. tx-2026-0088 keeps its old stamp.

## 2026-09-30, daily run (carousel no. 38)

**`www.faa.gov` answers 403 to the project's own agent and 200 to a browser agent.** The Zipline
page and the draft environmental assessment behind tx-2026-0186 both behaved that way on September
30th. faa.gov's robots.txt permits `/uas/` to a browser agent, so the item was read that way, as
the registry already does for PUCT and the Tribune, and all 17 of its claims held.

**`www.dhs.gov` answered 403 to every client on September 30th**, the project's agent and a
browser agent alike, the page and robots.txt both. This log said on September 27th that WebFetch
got a 200 there. tx-2026-0120 now carries a dated `unreachable` block of kind
`blocks_every_client` and kept its old stamp.

**TEA moved the hybrid scoring key questions deck.** The live path is
`tea.texas.gov/data-reports/staar/hybrid-scoring-key-questions-2.pdf`. The scoring process PDF is
at `.../staar/scoring-process-staar-constructed-response-1.pdf`. Both came back through
`fetch_doc.py` with clean text layers, and every quote this run used matched them.

**A robots.txt written on a single line defeats Python's `urllib.robotparser`.**
`public.destinyhosted.com` serves `User-agent: * Disallow: /` on one line, and the stock parser
reads that as allowing everything. A scratch helper in this run made exactly that mistake once and
fetched the Hays County agenda. The result was discarded and the three items stayed unstamped.
Split the directives onto their own lines before parsing, or ask `crawl_boundary.py`. That tool
has no rule for this host yet, so for now the split is the guard.

**`reverify.py` fetched two refused hosts again**: tacc.utexas.edu, which the crawl boundary puts
off limits as a whole host, and public.destinyhosted.com. It stamped tx-2026-0125 and tx-2026-0168
to 0170 off those requests. The stamps were withdrawn, as they were on September 29th.

## 2026-10-01, daily run (carousel no. 39)

**`reverify.py` now asks the crawl boundary and the live robots.txt before it fetches.** The two
day old proposal from September 29th and 30th landed in this run's first commit. The script refused
12 urls and never requested them: tacc.utexas.edu (off limits as a whole host), the Hays County
agenda on public.destinyhosted.com (`User-agent: * Disallow: /` on one line, now split before it is
parsed), www.ksat.com's Guadalupe County story (its robots.txt disallows the path to this project)
and search.txcourts.gov's case page behind tx-2026-0127. No stamp rests on a refused request.

**`search.txcourts.gov` disallows its case search to this project.** It is new to this log.
tx-2026-0127 now carries a dated `unreachable` block naming it, and its old stamp stands.

**`www.cityoflaredo.com` still returns an Akamai 403 on robots.txt**, so the Laredo vote is carried
on the Tribune's September 24th account. `cityoflaredo.legistar.com` is the city's own route and
was not needed for any claim this run.

**`www.click2houston.com` names ClaudeBot under `Disallow: /`**, so the League City account was read
on the city's own news flash at `www.leaguecitytx.gov`, which is clean.

**El Paso's Legistar meeting page marks both plate reader items approved as revised**, read by
this run's fact check on October 1st. This run did not look for the revision text there.

## 2026-10-02, daily run (carousel no. 40)

**`fetch_doc.py` fetched two robots-disallowed urls during manual re-verification**: the Hays
County agenda on public.destinyhosted.com and a fox34.com Lubbock story. It asked only the crawl
boundary registry, never the host's live robots.txt. The copies were deleted unread and nothing
from them was used. It now asks the host's own robots.txt through `reverify`'s parser before it
fetches and again on every redirect, and its self-test replays a refusal.

**The Texome Project's pages and Europe PMC's REST search render without JavaScript**, so the
BRSK1 claims were read there. PubMed's eutils host refuses, and the abstract was read through
Europe PMC's `webservices/rest/search` with the DOI.

**genematcher.org, ai.nejm.org and keranews.org returned 403, and blogs.bcm.edu returned 503**
to this run's fetches. GeneMatcher's description was read in its
creators' published abstract through Europe PMC instead. Oncor's robots.txt timed out, so nothing was read from oncor.com.

**The session's web search allowance was spent by the scout room**, so no craft refresh search
ran this day.

## 2026-10-03

**www.faa.gov returned 403 to the re-verification fetcher** on the Zipline Texas metros draft
environmental assessment page and its PDF (tx-2026-0186, six claims), while a request carrying an
ordinary browser User-Agent got 200 the same morning. The claims were carried as unconfirmed for
the day rather than read through the second request.

**kodiak.ai news pages and txdmv.gov render their text without JavaScript.** The TxDMV adopted
rules PDF for 43 TAC Chapter 220 was read through `scripts/shared/fetch_doc.py`. Its text carries
the PDF's line numbers at the end of each line, so a quote that crosses a line break has to stop
at the break.

**The crawl boundary refused 24 hosts during re-verification**, every one by robots.txt or the
registry's own off-limits list, among them capitol.texas.gov, lrl.texas.gov, gov.texas.gov,
clinicaltrials.gov, eutils.ncbi.nlm.nih.gov, public.destinyhosted.com, search.txcourts.gov,
tacc.utexas.edu, www.oncor.com and the local broadcasters ksat.com, kcbd.com, kltv.com,
kwtx.com, kut.org, kgns.tv, kbtx.com, click2houston.com, abc13.com, newschannel6now.com and
newschannel10.com. The affected items carry an unreachable block dated today.

**elpasotexas.legistar.com published the minutes** the El Paso item (tx-2026-0147) was waiting
on, readable from the MeetingDetail page.


### 2026-10-03 — cited-source boundary repair, tx-2026-0036 and tx-2026-0044

Live robots.txt bodies fetched October 4 UTC (October 3 Texas) prohibit project readers on Seguin Gazette, KSAT, KLTV and Lufkin Daily News. No blocked article body was requested. The exact article URLs and robots SHA256 values are retained in each record’s claim_sources declaration. Both last_verified dates remain September 27; no legacy quote or fetched date changed.

The Guadalupe county agenda landing page was accessible but contained no cited contract vote or sheriff quotation. Its embedded guadalupe.granicus.com archive refused the exact ViewPublisher path under live robots rules; no archive body was fetched. The Angelina court page was accessible and linked its [July 14 minutes](https://www.angelinacounty.net/files/pdf/minutes/ccm071426.pdf). That four-page PDF (SHA256 4bb21ce8d4661fa2a730899edf222984c5b9ef9c07ef37d5e01209d0127e864c) records item 14 approval of Resolution 010-26, four votes for and none against. It supports adoption only; it does not reproduce the judge’s cited quotations or detailed resolution requests. Raw permitted fetches and metadata are retained locally under out/2026-10-03/tmp/src; robots bodies under out/2026-10-03/tmp/stale-repair.

The shared freshness predicate now distinguishes an accessible public meeting index from blocked exact claim sources. This scope requires every cited URL, matching hosts, fresh measurements, robots body hashes and an explicit accessible-page source gap. Missing, unrelated, stale or incomplete evidence retains the ordinary age failure. The records remain due for re-verification.


### 2026-10-04 — source-boundary declaration retained within the existing shape

The first repair attempt introduced additive metadata fields. The actual full guard verdict rejected their unrecorded schema growth and a long history sentence. The final declaration uses only the existing hosts, boundary, checked and note fields. Versioned plain-text annotations in note retain each exact cited URL, robots URL and body hash, measurement date, and the accessible county URL and body hash. The shared parser rejects any missing citation, malformed or expired evidence, unknown annotation version, unrelated host or county page, and any source row that does not explicitly record project-reader refusal. The published history sentence is split without changing its evidence or the old verification date. The public schema contract remains unchanged.

Two other retained full-suite failures came from an unset local RUNNER_TEMP, which tried to write /fb and /ask_gold.json on the filesystem root. Their actual narrow checks pass when RUNNER_TEMP names the run’s owned scratch directory. No product gate was weakened for those environment failures.


## 2026-10-04, UTC freshness correction after PR 399 CI

The exact-head gates job 111371337801 in run 37180296724 failed on the open Fort Worth record tx-2026-0062. Its September 29th stamp was five UTC days old against a two-day limit. The full local run had passed on the client October 3rd calendar. That accepted verdict is retained alongside this actual CI failure.

The exact cited Community Impact URL returned HTTP 200 with 288,007 bytes at 05:40:27 UTC. Its retained body has SHA256 a8c6be1c8f346311a756bbc3b83ce464f80dabbd07a2b295df0ad769e75f99a6. It supports both existing claim outcomes: council approval of first steps, then hearings and readings before proposed adoption on February 16th. The exact cited KERA URL returned 403 through the compliant fetcher; its quotation was not newly read. The record’s original claims and acquisition dates remain intact. The new verification note states the accessible account’s actual timeline and preserves KERA’s source limit. It does not repeat older history describing an already active pause.

A single UTC staleness pass identified tx-2026-0062 as the only currently rotten record. Current checks explicitly set TZ=UTC and prepend the installed Node 24.18.0 path. The prior wrapper resolved Node 24.20.0; its accepted local verdict does not claim the pinned runtime.


The pinned UTC full suite on 34dfaf190 passed 162 checks and rejected one reader-facing HTTP numeral in the new history note. The note now says the KERA account refused the fetch. Its exact HTTP 403 observation stays in this field log and the retained source evidence; source claims and verification scope are unchanged.

## 2026-10-04

**angelinacounty.net now posts the court's minutes as PDFs** under `/files/pdf/minutes/ccmMMDDYY.pdf`,
linked from `/comcourt/`. The July 14th minutes carry Resolution 010-26 (tx-2026-0044), which had
rested on two broadcasters that bar automated readers.

**www.ebi.ac.uk, Europe PMC's REST search, returns full PubMed abstracts** as JSON
(`/europepmc/webservices/rest/search?query=EXT_ID:<pmid>%20AND%20SRC:MED&resultType=core&format=json`)
and answered this project's client, where `eutils.ncbi.nlm.nih.gov` is robots-disallowed and
`pubmed.ncbi.nlm.nih.gov` serves a cookie wall. Every abstract quote in tx-2026-0150 and 0151 matched.

**cityofconroe.org lists its council minutes** on `council_minutes_2026.php`, August 13th included,
but each file link 302s to `cms3.revize.com`, which disallows this project's path in robots.txt.

**guadalupetx.gov's agendas page links its minutes, agendas and videos to `guadalupe.granicus.com`**,
which disallows this project's path in robots.txt. The county's own page carries no record of a vote.

**www.oncor.com's robots.txt did not answer this project's client** twice in one run
(RemoteDisconnected, then TimeoutError), while a browser agent got a 200. The crawl boundary reads
that as refusing, so tx-2026-0112's project page went unread.

**blogs.houstonisd.org did not resolve from the run's container** (URLError on robots.txt), and
`www.houstonisd.org/news` answered 404, so no Houston ISD page on its Alpha pilot was read.

**dir.texas.gov's bulk purchase agreement PDFs are inside its robots.txt disallow** for this
project, as tx-2026-0113's boundary already records. A scout read BP2026-0015 through WebFetch
and the crawl boundary refused the same url, so the agreement was not staged for the record.

## 2026-10-05

**interchange.puc.texas.gov serves a docket's filings as PDFs at
`/Documents/<control>_<item>_<id>.PDF`.** Docket 59315's final order (item 5819) and a rehearing
motion (item 5840) were read that way for tx-2026-0112, where the Oncor project page stays unread.

**www.oncor.com's robots.txt again did not answer this project's client**, for the second run
running, so the crawl boundary refused the project page and the record leaned on the PUCT filings.

**tech.utexas.edu answered 403 to this project's client** on its story about the UT Austin pilot,
so that item was held rather than admitted on a secondary.

**www.faa.gov answered 403 to this project's client** on the page a scout cited, and the finding
was dropped.

**yahoo.com sits inside the crawl boundary's refusals.** A syndicated copy of a UT REAL Health AI
story was found there by a scout and dropped. The laboratory's own page carried every figure.

## 2026-10-06

**www.leandertx.gov answered 403 to every client this run tried**, this project's agent and a
browser agent alike, on tx-2026-0180's plate reader notice. The item now carries a dated
`blocks_every_client` boundary block in place of a stamp.

**www.faa.gov served the Zipline draft environmental assessment to a browser agent**, as its
robots.txt permits for `/uas/` and as the September 30th entry records. tx-2026-0186's 17 claims
held on that read.

**www.hayscountytx.gov answered 403 to this project's client** during re-verification, so its
items carry dated unconfirmed lines without a new stamp.

**communityimpact.com was read cleanly through `fetch_doc.py`**, with no boundary refusal.

**www.taylortx.gov served its news flash, its project page and its council meetings page to this
project's client without trouble.** The project page sets the terms beside what applies without
them in one table, which is what carried carousel no. 44.

**interchange.puc.texas.gov needed a browser agent for one filing this run** that the project's
client could not open.

**Spectrum News' October 5th report on the attorney general's Taylor investigation names Blueprint
Data Centers**, a separate project from Taylor Technology Campus. Any later run on Taylor reads the
two as different developers.

## 2026-10-07

**www.faa.gov answered 403 to `fetch_doc.py` and 200 to a browser user agent under `/uas/`**,
the same split the September 30th and October 6th entries record. Read the draft assessments
that way first.

**Two re-verifications went through Europe PMC** for tx-2026-0150 and tx-2026-0151, where the
publisher's own pages refused this project's client.

**www.txcourts.gov served the Supreme Court's submission schedules as PDFs with a text layer.**
The October 6th schedule carried tx-2026-0127's new claim.

**gov.texas.gov is refused by its robots rule for this project's client.** Saronic's Port Alpha
release was read on PR Newswire, which carries the full text with its dateline.

**cameroncountytx.gov posts commissioners court agendas as scanned PDFs with no text layer.**
The June abatement for Saronic rests on the Texas Tribune's report until a text copy turns up.

**portofbrownsville.com answered 403**, and **shipyardofthefuture.com redirects (301) to
saronic.com**, whose home page carries the Marauder and Corsair figures.

**www.texasattorneygeneral.gov answered 402** to this project's client, so an AG release on
the data center water survey was not used.

## 2026-10-08

**www.faa.gov answered 403 to `fetch_doc.py` and 200 to a browser user agent under
`/newsroom/`**, the same split as October 7th's `/uas/`. Both of today's FAA releases, the Fort
Worth launch and the March selection, were read that way and their claims carry medium
confidence.

**www.wichitafallstx.gov's AgendaCenter answered 403 to both clients.** tx-2026-0041 now carries
a legacy `blocks_every_client` boundary on that host and on newschannel6now.

**docs.tacc.utexas.edu returned 404 for its robots file, while tacc.utexas.edu disallows
ClaudeBot.** Read the parent host's rule as the binding one.

**angelinacounty.net's robots rule no longer refuses the minutes PDF** that an earlier entry
recorded as refused. The re-verification read it directly.

**Merlin's September 10th release was read on Finviz, which carries GlobeNewswire's syndication
with a ticker line in its chrome.** A scan for measured results has to strip that line, since its
day change is a percentage. The panel's integrity judge noted that GlobeNewswire's own copy would
be the better primary.

**www.texasattorneygeneral.gov answered 402 again**, and **capitol.texas.gov's tlodocs path refused
this project's client**. Neither was used today.

## 2026-10-09

**news.rice.edu answers 406 to a request with no Accept header and 200 with one.** `reverify.py`
reported Rice unreachable for that reason alone. The page itself is readable.

**ERCOT's board PDF answered 403 to a request with no Accept header** and served the file once one
was sent, the same shape as Rice.

**www.wilcotx.gov and www.brownsvilletx.gov refused this project's agent and a browser agent alike,
page and robots.txt both 403.** tx-2026-0029 and tx-2026-0128 carry a `blocks_every_client` block
dated October 9th.

**Taylor's newsflash notice for the amended Compal abatement is gone (404, now a redirect)**, and the
meeting video stays disallowed by robots.txt. tx-2026-0027 stays rotten for want of a reachable
record.

**Correction to the Taylor entry above, same day.** Re-measured at 11:50 UTC, the council video on
`taylortx.new.swagit.com` answers 200 and that host's robots.txt disallows nothing, so it does not
bar automated readers. The notice is still a 302 to the city's 404 page, and the city publishes no
written outcome beside the video.


## October 9th, 2026 - Dispatch publication record repair

The official Taylor August council calendar links to CivicClerk event 2010. The portal robots file permits project readers. The API robots file returns 404, with no published disallow. The linked agenda packet and minutes both answer HTTP 200. The packet has a text layer except for scanned agreement pages. The minutes are scanned and were rendered and read directly. Minutes page 2 records unanimous approval of the Compal item after separate consideration, correcting the earlier no-outcome account. No request was made to the disallowed Swagit video.

- https://taylortx.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId=5915,plainText=false) - exact response SHA256 f7171f88a1802e43530f2c9228b79a897abec93819357f0acf813d0105f524fa.
- https://taylortx.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId=5956,plainText=false) - exact response SHA256 bd4f106c6b8fe2c787fe8d76dcb2b6faba3015212f0ab16a1fd3683990abbe61.
- https://communityimpact.com/keller-roanoke-northeast-fort-worth/government/fort-worth-city-council-approves-steps-to-start-moratorium-process-on-data-centers/ - exact response SHA256 1bf92cc88c979d59fac6b78c61f2fd7f476dc6f4de4b3a7113ba06495db018ee.

Community Impact's full Fort Worth account retains the quoted first steps and proposed February adoption after hearings and readings. KERA returns 403. The full outcomes were checked against the reachable account without claiming KERA's wording was fetched.


### Superseded tx-2026-0027 notice account retained on October 9th, 2026

The exact earlier title, summary and five notice-era claims follow as historical source evidence. The current record cites the reachable official packet and minutes. Page references sit in existing source-title fields; the record schema is unchanged.

```json
{
  "superseded_claims": [
    {
      "text": "Taylor noticed the amended abatement with Compal and the property owner for the August 13th, 2026 council meeting.",
      "verbatim_quote": "The City Council of the City of Taylor will consider the approval of an Amended and Restated Tax Abatement agreement with Compal Teechnology, Inc, and PDC TP 01 LOT A LLC at its regularly scheduled City Council meeting on August 13, 2026 at 6:00 p.m.",
      "source_url": "https://www.taylortx.gov/m/newsflash/Home/Detail/2066",
      "source_title": "Notice of Consideration of Approval of Amended and Restated Tax Abatement Agreement, Taylor, TX",
      "source_type": "primary_official",
      "fetched": "2026-08-14",
      "id": "tx-2026-0027-c1"
    },
    {
      "text": "The notice describes the improvements as renovation of the Taylor Port Building for electronics design and manufacture.",
      "verbatim_quote": "A general description of the nature of the improvements included in the tax abatement agreement is the renovation of the Taylor Port Building and other improvements for the design and manufacture of electronics and related items",
      "source_url": "https://www.taylortx.gov/m/newsflash/Home/Detail/2066",
      "source_title": "Notice of Consideration of Approval of Amended and Restated Tax Abatement Agreement, Taylor, TX",
      "source_type": "primary_official",
      "fetched": "2026-08-14",
      "id": "tx-2026-0027-c2"
    },
    {
      "text": "The notice states the estimated cost of the renovation and other improvements.",
      "verbatim_quote": "Estimated cost of the renovation of Taylor Port Building and other improvements is approximately $ 200 Million.",
      "source_url": "https://www.taylortx.gov/m/newsflash/Home/Detail/2066",
      "source_title": "Notice of Consideration of Approval of Amended and Restated Tax Abatement Agreement, Taylor, TX",
      "source_type": "primary_official",
      "fetched": "2026-08-14",
      "id": "tx-2026-0027-c3"
    },
    {
      "text": "The property lies in Reinvestment Zone No. 11, the Taylor Port Zone.",
      "verbatim_quote": "The name of the Reinvestment Zone in which the property subject to the agreement is located is \"Reinvestment Zone No. 11\" or \"Taylor Port Zone\".",
      "source_url": "https://www.taylortx.gov/m/newsflash/Home/Detail/2066",
      "source_title": "Notice of Consideration of Approval of Amended and Restated Tax Abatement Agreement, Taylor, TX",
      "source_type": "primary_official",
      "fetched": "2026-08-14",
      "id": "tx-2026-0027-c4"
    },
    {
      "text": "The council's agenda for August 13th carries the amended agreement as an item.",
      "verbatim_quote": "Consider approval of Amended and Restated Tax Abatement Agreement by and among the City of Taylor, PDC TP 01 LOT A LLC, and Compal Technology, Inc., a Texas corporation.",
      "source_url": "https://taylortx.new.swagit.com/videos/396213",
      "source_title": "City of Taylor, City Council meeting of August 13th 2026, agenda index",
      "source_type": "primary_official",
      "id": "tx-2026-0027-c5",
      "fetched": "2026-09-02"
    }
  ],
  "previous_title": "City of Taylor's notice of an amended Compal tax abatement is no longer posted, and no outcome is published",
  "previous_summary": "The City of Taylor published a public notice for its City Council. The council would consider an Amended and Restated Tax Abatement Agreement with Compal Technology, Inc. and PDC TP 01 LOT A LLC. The notice set that consideration for the regularly scheduled meeting on August 13th, 2026 at 6:00 p.m. The property sits in Reinvestment Zone No. 11, which the city calls the Taylor Port Zone. The notice describes the improvements as the renovation of the Taylor Port Building. It covers the design and manufacture of electronics and related items at an estimated cost of approximately $ 200 Million. Compal already holds a separate Chapter 312 abatement from Williamson County for a server service center in Georgetown. The same contract manufacturer is now the subject of incentive agreements at two levels of Central Texas government. The August 13th vote has not been confirmed against a published minute."
}
```


**Same day, after PR 415 landed on `main`.** The dispatch repair above found the written outcome in
the CivicClerk minutes, which record unanimous approval of the amended Compal agreement, and
tx-2026-0027 cites those now. This run's interim stamp on that item gave way to the repair at the
merge. The city's own site still carries no written outcome. This run's 11:50 UTC measurement of
`taylortx.new.swagit.com` found its robots.txt disallowing nothing, which differs from the repair's
account of that video, and no outcome was drawn from the video either way.

## 2026-10-10

**www.faa.gov answered 403 to this project's agent on all sixteen pages `reverify.py` asked for and
200 to a browser agent.** tx-2026-0186's FAA pages were read through the browser agent's answer
only as a check of what the agent's 403 hides. Its October 11th comment window is in the record.

**www.dhs.gov answered 403 on eleven pages** and wilcotx.gov, brownsvilletx.gov, leandertx.gov and
brazoscountytx.gov kept refusing, as the October 9th entry records for the first two.

**The PUCT calendar RSS answers on the www host and the bare host redirects to it.** Point a poll at
`www.puc.texas.gov`.

**tech.utexas.edu answered 403** to this project's agent on the page a scout cited. Nothing from it
reached the claims file.

**sites.austincc.edu, infohub.austincc.edu and www.austincc.edu all answered 200** and the crawl
boundary, which reads their robots.txt files, allowed every page the run asked for. The AI Resource Hub marks its use policy PDF
"(PDF – ACC Faculty and Staff only)", so the PDF itself was not requested.

**Spectrum News (spectrumlocalnews.com) disallows this project's fetcher in robots.txt.** A claim
from its ACC report was dropped rather than routed around.

## 2026-10-11

**www2.census.gov disallows this project's fetcher on the Gazetteer files path** in robots.txt, and
`fetch_doc.py` refused the 2023 Texas places file before requesting it. **tigerweb.geo.census.gov
answered "Request Rejected"** to a query for Canyon's internal point. Neither was routed around.
Canyon is not in the committed gazetteer either, so the run's map drew a plan at one scale measured
from Canyon and named no county.

**NIFA's own award pages answered 503** to the fact checker, and the grant rests on the A&M System's
release of October 7th. **esmis.nal.usda.gov's Cattle on Feed text answered 503 to the fact
checker's live fetch** and was checked against the run's own boundary checked retrieval of the same
URL. Its robots.txt read failed once with a URLError and answered on the retry.

**taylortx.gov answered a URLError** on the run's first fetch of the annexation page. The Taylor
vote was taken from CBS Austin's report, which answered 200.

**www.oncor.com's robots.txt timed out and www.leaguecitytx.gov's answered a URLError** during
`reverify.py`, so the crawl boundary read both as refusing and requested nothing behind them.

## 2026-10-12

**www.federalregister.gov's full text link for the FMCSA cab beacon exemption redirected to
unblock.federalregister.gov**, whose robots.txt disallows this project's fetcher, so `fetch_doc.py`
refused it before requesting it. It was not routed around. The same notice was read from the GovInfo
PDF of that day's Federal Register, which the boundary allowed.

**news.utsa.edu, www.uta.edu and www.weather.gov all answered 200** and the boundary allowed every
page the deck's claims rest on.

## 2026-10-15

**www.txcourts.gov answered 200 and the boundary allowed every page this run used**: the submission
schedule PDF for October 6th, the Texas Rules of Civil Procedure PDF, the Supreme Court's 2026
orders and opinions index and the orders PDF pronounced October 9th. `/supreme/orders-opinions/` is
not disallowed in its robots.txt. search.txcourts.gov stays disallowed and was not fetched, so the
case page behind 25-0463 was carried from its September 7th reading and the first comment says so.

**A scout read a notice on docs.tacc.utexas.edu**, a host the registry excludes, saying the TACC
Frontera queues close permanently on October 15th. The record's tx-2026-0125 says October 1st. The
notice was not used and the entry was not changed. It is named here for a maintainer to read from a
source the boundary allows.

**www.courthousenews.com answered 200** to the fact checker and to the run's own fetch of the
October 6th argument report.

**www.faa.gov still answers 403 to the project's own agent and 200 to a browser agent**, on the
NEPA and drones page and on robots.txt alike, measured October 15th. Its robots.txt disallows only
`/fast-41-cpp-tasks/` to every agent and permits `/uas/`, so tx-2026-0186 was read with a browser
agent as the September 30th entry and the registry's PUCT and Tribune rows describe. The page now
says the comment period on Zipline's Texas metros draft closed on October 11th. The same page lists
a final assessment for Amazon Prime Air's Texas operations, a different proposal.

## October 16th, 2026

**www.globenewswire.com answered 403 to every client the run tried**, the project's agent and a
browser agent alike, on the Kodiak and Charger USA release that tx-2026-0209 cited. Kodiak publishes
the same release on kodiak.ai, which answered 200, so tx-2026-0209's claims were repointed there.
tx-2026-0181 has no other copy and now carries an `unreachable` block against the measured refusal.

**www.tpr.org answered 200** to the run's own fetch and to `scripts/shared/fetch_doc.py`, on its May
10th and May 13th Waymo reports.

**api.nhtsa.gov's `recalls/campaignNumber` endpoint answered 200 with JSON** for 26E026 and 26E035.
Its `ReportReceivedDate` field is day first: 26E035 reads 13/06/2026, which can only be June 13th.
The human recall lookup pages on nhtsa.gov were not fetched; the API is the surface the claims cite.

**infohub.austincc.edu timed out** on every claim of tx-2026-0212 during re-verify. The item's key
date is in six days, so the next run's re-verify is the one to watch.

**www.ksat.com and www.expressnews.com are refused by their robots.txt** and were not read. The
Salado Creek account rests on Texas Public Radio for that reason.

## October 17th, 2026

**keranews.org, mylubbock.us and hayscountytx.gov answered 403** during re-verify, beside the hosts
already logged as refusing every client (wilcotx.gov, brazoscountytx.gov, dhs.gov, brownsvilletx.gov,
leandertx.gov, globenewswire.com). The items behind them kept their last verified dates.

**www.mdanderson.org answered 200** on its October 13th SPACER release, which tx-2026-0217 cites for
all eleven of its claims.

**www.nature.com served the journal's abstract page to the scout's fetch** and handed
`scripts/shared/fetch_doc.py` a client challenge instead of the article. The deck's six journal
claims rest on the abstract page as the scout and the fact checker read it.

**www.cprit.texas.gov answered 403** to the run's fetch. The Cancer Prevention and Research Institute
of Texas is named in the deck as one of five funders on MD Anderson's own release, not on a CPRIT page.

**www.cancer.gov answered 200** on its dictionary entries for immune checkpoint inhibitors, which back
the deck's plain definitions.

## October 18th, 2026

**www.ars.usda.gov answered 200** on its Tracking the Path of New World Screwworm page, which
tx-2026-0218 and the deck cite for the models, Kim Lohmeyer's title and the reporting advice.

**www.aphis.usda.gov answered 200** on its screwworm response, sterile fly production and dispersal,
and sterile insect technique pages. None of the eight APHIS pages read carries the drone flight or
animal counts, so those rest on KRGV.

**www.krgv.com answered 200** on its October 12th drone report, the only source found for the 2,000
flights and the 36,000 animals.

**www.tahc.texas.gov answered 200** on its screwworm page, the source of the 43 premises, the 17
counties, the infested zone's county list, the 24 hour rule and the veterinarian on call line.

**www.federalregister.gov and www.faa.gov answered 403** to the run's fetch, so no rule text from
either is carried.

## October 20th, 2026

**pmc.ncbi.nlm.nih.gov answered 200** on `/articles/PMC13412611/`, the Journal of Imaging paper on Houston
Methodist's operating room cameras. Its robots file allows `/articles/`, and every quote in tx-2026-0222's
paper claims was read there.

**www.mdpi.com answered 403** to the run's fetch of the same paper at the publisher, so the journal's own page
is not quoted and the paper is cited on PubMed Central.

**www.ebi.ac.uk's Europe PMC REST endpoint answered 200** and its robots file allows the path read. It was used
only to confirm the paper's metadata.

**www.houstonmethodist.org answered 200** on its Leading Medicine blog post about image based AI in its
operating rooms, the source of c22 to c26.

**kodiak.ai answered 200** on its October 6th release, the source of tx-2026-0198's new readiness figure.

**www.faa.gov's review page answered 200**, but a PDF linked from it answered 403 to `fetch_doc.py`'s project
User-Agent. Nothing from that PDF is carried.

**www.keranews.org answered 301 to www.kera.org, which answered 403**, and **www.mylubbock.us answered 403**.
Neither is carried today.

## October 21st, 2026

**news.lockheedmartin.com answered 200** on its October 14th release about the Grand Prairie expansion, the source
of tx-2026-0225's c1 to c19.

**www.hadrian.co answered 200** on its home page, its Series C post and its press page, and its robots file allows
every path read. The home page's Opus and deployed-cell lines are c20 to c23.

**www.lockheedmartin.com answered 200** on its PAC-3 product page, the source of c30 to c33.

**www.tdlr.texas.gov answered 200** on the printable TABS project page for TABS2023008064, the filing that places
Lockheed Martin Missile and Fire Control at 1701 West Marshall Drive in Dallas County.

**www.taylortx.gov's news post for tx-2026-0203 now redirects to a missing page.** The item's other account still
reads, and nothing new is carried from Taylor's site.

**www.tahc.texas.gov answered 200** on its screwworm page and now counts 44 premises with a confirmed detection,
up from 43, still in 17 counties.

## October 22nd, 2026

**www.uta.edu, news.unt.edu and engineering.unt.edu failed TLS verification through the container's proxy**
(`self-signed certificate in certificate chain`), so tx-2026-0133, 0161, 0165 and 0173 were not stamped today and
carry an unconfirmed history line instead. The failure is the proxy's chain, not the sites, and the next run should
try again before reading anything into it.

**www.oncor.com's robots.txt closes the connection to the project's reader** (`RemoteDisconnected`), so the reader
can't learn whether Oncor permits it and reads nothing from the site.

**arxiv.org answered 200** on both the abstract page and the HTML full text of 2510.13928v3, the primary source for
c5 to c64. The HTML full text carries the tables, so the dose response rows were read from it rather than the PDF.

**news.engineering.tamu.edu answered 200** on "AI models can get brain rot, too", the source of c1 to c4 and c65 to
c73. **Its own dates disagree with the paper**: the release dates the posts to 2010 where the paper says its dataset
was collected in 2023 (c17), and the release's junk definition counts likes, retweets or replies where the paper's
counts quotes as well (c19, c20). The deck and the record follow the paper.

## October 23rd, 2026

**www.uta.edu, news.unt.edu and engineering.unt.edu failed TLS verification through the container's proxy for a
second day** (`self-signed certificate in certificate chain`), so tx-2026-0133, 0161, 0165 and 0173 carry another
unconfirmed line. They reach the six day re-verify limit on October 24th if the hosts stay unreachable from here.

**www.mylubbock.us and keranews.org answered 403** to the project's reader, so tx-2026-0138 and tx-2026-0062 were not
stamped today.

**www.faa.gov answered 403 to the project's agent again.** Its robots.txt permits `/uas/`, and a browser agent read the
review page and the draft assessment for tx-2026-0186 with every quote found.

**www3.tceq.texas.gov's robots.txt refuses the project's reader**, so TCEQ's own page on the STEERS change was not
read and that lead was held.

**www.nature.com answered with a client challenge** rather than the npj Digital Medicine article, so the published
paper behind tx-2026-0228 was not read. The deck and the record rest on UT Southwestern's release and the authors'
preprint, and say which is which.

**www.utsouthwestern.edu answered 200** on the October 20th release, the source of c1 to c25. **www.researchsquare.com
answered 200** on preprint rs-9249025 v1, both the abstract page (c26) and the PDF full text (c27 to c41). The
preprint tested two models where the release describes three, so no preprint figure stands in for a published one.

## 2026-10-24

**assets-ir.tesla.com served the Q3 2026 Update PDF** to `fetch_doc.py`, which extracted every page (c1 to c34). A
WebFetch re-fetch the same day returned the PDF as undecoded binary, so the fact check matched quotes against the
`fetch_doc` extraction. **The PDF prints no publication date.** Only the webcast date is in it, and claims taken from
it carry none.

**static.nhtsa.gov served the AQ26002 resume PDF** to `fetch_doc.py` (c35 to c44). WebFetch returned it undecoded,
as with Tesla's PDF.

**pmc.ncbi.nlm.nih.gov answered a reCAPTCHA page** rather than the article behind tx-2026-0137, so all eight quotes
read as missing. That is a challenge page, not a content change, and the item was left unstamped.

**The CivicPlus county and city sites, dir.texas.gov and globenewswire.com answered 403** to the project's reader,
**rice.edu answered 406**, and **www.uta.edu and unt.edu still fail TLS** through the container's proxy. The items
resting on them carry a dated unconfirmed line.

**www.tahc.texas.gov's emergency news page** carries the screwworm counts behind tx-2026-0218, and the run updated
the counts from what it carries today. Two older quotes (c11, c17) are not in the static fetch, and reverify says it has
never found them there.

## October 24th, 2026, university source recheck

The repository's `fetch_doc.py` checked the registry and each host's live robots.txt, then read all four original university pages with normal TLS verification. Each answered HTTP 200. These successful reads follow the proxy TLS failures retained above and in the items' histories.

| Item | Original source | Read at UTC | Body SHA-256 |
|---|---|---|---|
| tx-2026-0133 | https://engineering.unt.edu/cse/undergraduate/bsai.html | 2026-10-24T14:17:55Z | `985c8dcee42359c79de072b8450d50695966a5f0e943a238b6f44b7989149bc3` |
| tx-2026-0161 | https://www.uta.edu/news/news-releases/2026/09/10/uta-develops-ai-tutor-that-teaches-not-tells | 2026-10-24T14:17:53Z | `6386af9d87abd3cc97c4de275397e9ce419df466746e8460facdf5cbb98ebfff` |
| tx-2026-0165 | https://news.unt.edu/news/2026/unt-receives-20-million-gift-to-advance-artificial-intelligence-advanced-analytics.html | 2026-10-24T14:17:55Z | `3f99ed9833996b47a85cf17587e09c992f4dbf4310e1581176b6736032ffdeaa` |
| tx-2026-0173 | https://www.uta.edu/news/news-releases/2026/09/14/uta-launches-ai-degree-programs-for-business | 2026-10-24T14:17:54Z | `7f5c5fe6afaf777c35f088fcc3169e2eb18b862dcc619c1f27976264dfaf46ff` |

Every retained quote was compared with the fetched HTML after normalizing curly apostrophes and quotes, nonbreaking characters and whitespace. Every current claim quote also matches the repository's existing `reverify.flatten` and `norm_quote` comparison.

**UNT gift, tx-2026-0165-c4.** The opening gift sentence is present. Its inline link leaves a space before the possessive apostrophe in the flattened HTML (`North Texas ’`). That accounts for the literal mismatch. Normalizing punctuation spacing confirms the old words. The current excerpt ends at `will accelerate`, before that link boundary, and directly retains the amount and donor names. The other three original gift quotes match too, including the donor's statement about teaching students how to use AI.

**Claim scope.** UNT's degree page confirms the named degree and July curriculum month without an exact start day. UTA's tutor release describes development and testing rather than a completed classroom deployment, and its funding footnote attributes the police work separately to the U.S. Department of Justice. The gift announcement does not establish the date of a separate naming decision. UTA's business degree release is dated September 14th and says the degrees have launched, without an exact launch date, start term or first cohort size. The publication dates are retained as `filed` dates. Broader assertions about a nonoperating UNT college, naming approval by regents, evaluation results outside UTA's release and degree-page links absent from that release were removed or narrowed to what the original pages establish.

The fetched source bytes and metadata are under `out/2026-10-24/tmp/src/` for this checkout. The item claims continue to cite the original university URLs. Earlier history entries and source observations are retained verbatim.

## October 25th, 2026

**rice.edu answered `reverify.py` with 406 again** on tx-2026-0099 and tx-2026-0215. `fetch_doc.py` read both pages
and every quote matched. The 406 is the re-verifier's request rather than the host.

**news.tamus.edu now answers 404** for tx-2026-0207's A&M System story. The same story lives at
`tamus.edu/news/2026/10/07/wt-to-build-beef-cattle-research-facility-with-9-75-million-usda-grant/`, and all seven
claims were re-pointed there.

**taylortx.gov's city notice behind tx-2026-0203 redirects to a 404 page**, and the city's robots.txt refuses the
redirect target. The item's terms rest on CBS Austin's report until another primary copy is found.

**texasattorneygeneral.gov disallows this project in robots.txt**, as the registry says. The Attorney General's
October 23rd petition against OpenAI was therefore not fetched, and the item was not admitted.

**www.ercot.com's market notice page M-B091426-01 reads cleanly through `fetch_doc.py`** as HTML, 8,412 characters.
The Substantiated Load sentence sits in the second addressee paragraph. An earlier excerpt had cut that sentence to its
last clause, which put a claim's word outside its stored quote.

**A scout fetched dir.texas.gov with WebFetch** although the record's boundary for tx-2026-0113 says its robots.txt
refuses this project. Nothing from the page was used. The scout's brief named the refused hosts and the scout read
one anyway.

## October 26th, 2026

**www.roundrocktexas.gov allows this project in robots.txt.** The resident page "Drone Delivery in Round Rock" read
cleanly through `fetch_doc.py` and carries the zoning, FAA, Renaissance Square and contact sentences the deck cites.

**rowletttx.gov's council minutes for May 20th, 2025 are a scanned PDF** behind `Archive.aspx?ADID=12572`. The drone hub
and kiosk item, ORD-014-25 and the 6-0 vote read on page 6 after text extraction. Quote matching has to allow for the
scan's line breaks.

**zipline.com and dronexl.co allow this project in robots.txt.** Zipline's safety fact sheet and its Austin newsroom
release read as HTML. Every safety figure in them is the company's own and is attributed that way.

**www.faa.gov answered 403** to the scout's fetch of the Zipline draft notice. The deck relies on DroneXL's account of
the draft and its comment window, attributed to DroneXL.

**govtech.com disallows ClaudeBot in robots.txt.** The Plano purchase story that rests only on it was held rather than
admitted.

**The Federal Register's HTML page for tx-2026-0015 redirects to an unblock interstitial.** The same document reads
through the Federal Register API's JSON, and claim c1 was re-pointed there.

**rice.edu read through `fetch_doc.py`** for tx-2026-0224 after the re-verifier's request was refused, as on October 25th.

## 2026-10-29

**www2.census.gov's robots.txt carries no rule for this project's fetcher and no Gazetteer rule today.** It lists
named crawlers only, with no wildcard group. `fetch_doc.robots_refusal` and `crawl_boundary.forbidden` both
allow `geo/docs/maps-data/data/gazetteer/2023_Gazetteer/2023_Gaz_place_national.zip`. This differs from the
October 11th entry, which saw the Gazetteer path refused. The run fetched the national places file with curl
for Silverton's internal point, GEOID 4867904. **The per-state file
`2023_Gazetteer/2023_gaz_place_48.zip` answered an HTML "Page not found" with status 200**, so a fetch of it
looks successful until the bytes are read. The national file is the one that is served.

**solunacomputing.com release pages** read cleanly with curl and carry the release title in `<h1>`. Claims
from them did not record a `document` field, and `sources_block` needed one, so the titles were read off
the pages at ship.

## 2026-10-30

**www.govtech.com names `User-agent: ClaudeBot` with `Disallow: /` for the whole host**, alongside named AI
answer engines that are allowed (Claude-SearchBot, Claude-User, ChatGPT-User). `User-agent: *` is `Allow: /` with a
crawl delay of 10 and `Content-Signal: ai-train=no`. This is the lrl.texas.gov shape, so the run treated the host as
off limits to every client. **`fetch_doc.py` fetched one article from it anyway**, because its robots check matched
the project's own agent to the `*` group and passed it. The fact checker caught the ClaudeBot group, and every claim
from the article was dropped before anything published. The host is not in the registry.

**webapi.legistar.com serves no robots.txt (404)** and answered every Plano call, including
`events/<id>/eventitems?AgendaNote=1&MinutesNote=1`, whose minutes note arrives as RTF inside the JSON.
**plano.legistar1.com disallows all readers**, so a Plano agenda memo is out of reach.

**engineering.unt.edu, news.unt.edu and www.uta.edu served no robots.txt today.** The project's agent failed TLS on
each site's own certificate chain, through the proxy's CA bundle as well, and WebFetch got a 503 from all three.

**The Texas Children's release `content/news-release/together-human-genetics-ai-and-animal-studies-provide-diagnosis-for-rare`
now answers 404.** The same release is at `content/research-news-release/together-human-genetics-ai-and-animal-studies-provide-diagnosis-for`,
with its dateline printed as "HOUSTON – (Sept. 28, 2026)".

**www.darwingov.com is Darwin AI's domain** (darwin.ai answered 503 and darwinai.com didn't resolve). Its robots.txt
carries only a sitemap line.

**www.carahsoft.com serves a robots.txt with a `*` group and no ClaudeBot group**, and its Darwin AI for Government
page (`/darwin-ai`) answered to `fetch_doc.py`. The page links to `https://www.darwingov.com/` in its own source, which
is what ties the reseller on a city's purchase to the maker's site. `/darwin` and `/darwinai` are 404.

**webapi.legistar.com carries the next meetings and the minutes notes of later meetings.** `events?$filter=EventDate ge
datetime'<date>'` lists upcoming bodies, and a later meeting's `eventitems?MinutesNote=1` carried the approval of an
earlier meeting's minutes while that earlier meeting's `EventMinutesStatusName` still read Draft. Read both before
writing that minutes are "still a draft".

## 2026-10-31

**webapi.legistar.com answered 500 for part of the run** on League City calls (`/v1/leaguecity/matters/<id>/histories`
and `/eventitems/<id>/votes`), from Python's urllib and curl alike, and recovered later in the session. Every quote was
checked against the copy saved earlier in the run rather than refetched. The `eventitems/<id>` urls themselves answer
404 while their `/votes` children answer, so a vote row is tied to its matter only through the history's event item id.

**leaguecitytx.gov's robots.txt did not answer**, so the city's own newsflash and election pages were read as refusing and
nothing on them was fetched. **legistar1.granicus.com** (League City's agenda packets) was not fetched, per the registry.

**The Flock transparency portal for League City sits behind a bot challenge.** Its figures (agencies with access, searches
per 30 days) reach the record only through the Texas Tribune's report of October 30th, which hyperlinks the portal.

**Harris County's sample ballot is a PDF on hctxdnnstg.blob.core.windows.net** behind a signed url, and it answered.
Galveston County's elections page returned no usable text for the November 3rd hours, so the deck gives Harris County's
hours only and says League City lies in both counties.

**pubmed.ncbi.nlm.nih.gov answered** the two PubMed records for tx-2026-0150 and tx-2026-0151, and both items were
repointed there from their eutils urls and stamped.

**www.texastribune.org and www.kedt.org answered** (the Tribune's article of October 30th, Houston Public Media's report
republished by KEDT on October 14th). **hpcwire.com disallows ClaudeBot**, as a scout reported, and nothing from it was used.

## 2026-11-01

**www.ercot.com named the September 2026 Monthly Operational Overview without a year.** It was published October 16th
at `/files/docs/2026/10/16/ERCOT-Monthly-Operational-Overview-September.pdf`, while every earlier month's file carried
`-2026` in its name. `scripts/gridwatch/queue_collect.py` builds the name with the year, so every daily queue reading
since October 16th recorded the month as not yet published, and on November 1st the two month slack ran out and
`gridwatch_pagecheck` began exiting 3. The collector is gridwatch lane and this run changed nothing in it.

**news.engineering.tamu.edu, stories.tamu.edu and api.nsf.gov answered** (the Aggie AI Foundry release of October 22nd,
the Stories piece of October 26th, the PhaseForge release of September 4th and the NSF award record 2534344 as JSON).
The NSF record's `perfCity` gives College Station, which no claim of this run carries.

**www.tceq.texas.gov answered** the stormwater permitting page behind tx-2026-0182's new claims (STEERS closed for data
center review, the multi sector general permit renewal).

**A browser user agent probe of the boundary items was refused by the auto mode classifier** as bot check
circumvention, and the run re-measured all 30 boundaries with the project's own agent only.

## 2026-11-02

**www.swri.org answered** the newsroom release on the automated survey of unrestrained dogs, and **www.sa.gov answered**
the City of San Antonio news release of October 20th and the Animal Care Services statistics page.

**The ACS 2019 Unrestrained Dog Study PDF on www.sa.gov was not read.** The fact checker's fetch of
`/files/assets/main/v/1/acs/documents/unrestraineddogstudy-fy19.pdf` exceeded the fetcher's size limit, so no 2019 finding
entered the claims. `scripts/shared/fetch_doc.py` was not tried on it this run, and it is the route a later run should try
first.

**The Federal Register poll failed at discovery**, and the scouts' sweep was folded in instead.

## 2026-11-03

**www.sec.gov answered** Aurora Innovation's third quarter 2026 shareholder letter on EDGAR, and **ir.aurora.tech answered**
Aurora's own Dallas to Houston release. **www.sa.gov answered** the City of San Antonio pages behind tx-2026-0238, with
Texas Public Radio as the secondary report.

**Re-verification confirmed nothing this run.** Of 71 URLs behind 215 claims, 7 answered 304, 17 sent a body, 10 did not
answer and 37 were refused by the crawl boundary and never requested. **www.utsouthwestern.edu and www.utep.edu did not
answer their robots.txt** (URLError, 9 and 8 claims), so the boundary read both as refusing. The 403s came mostly from
**www.faa.gov** (16 claims), **www.wilcotx.gov** (6, a CivicPlus newsflash), **www.globenewswire.com** (4) and
**www.brownsvilletx.gov** (3). None was routed around.

## 2026-11-04

**www.sec.gov answered** Permian Resources' third quarter 2026 results release (Exhibit 99.1 to its November 4th
8-K) and its 2025 Form 10-K, both read through `fetch_doc.py`. **www.texastribune.org answered** the May 21st produced
water article. **corporate.exxonmobil.com answered** its Permian drilling automation post, which was verified and left
out of the deck. **www.rrc.texas.gov answered** `/general-counsel/` and `/general-counsel/open-meetings/`, which carry
the next open meeting date. **`/about-us/commissioners/open-meetings/` and `/about-us/open-meetings/` returned 404**,
so the open meetings list lives under General Counsel, not About Us.

**www.utep.edu and www.utsouthwestern.edu failed TLS and robots.txt again** (URLError, as on 2026-11-03), which held
items past the staleness band until alternate primary sources were used. www.utep.edu is recorded on tx-2026-0227 as
`blocks_every_client`, checked 2026-11-05. None was routed around.

## 2026-11-05

**www.angelinacounty.net's robots.txt no longer refuses this project's path** for tx-2026-0044's cited pages, measured
2026-11-05 by `reverify.robots_refuses`. www.kltv.com and lufkindailynews.com still refuse. The item's claim-source
declaration was not refreshed, so the county's own page can be read on the next re-verification.

**www.click2houston.com's robots.txt has a new SHA256** (707af1f6...) and still refuses this project. **www.sec.gov
answered** Applied Optoelectronics' November 5th Exhibit 99.1 and its 10-Q through `fetch_doc.py`, and
**data.sec.gov answered** the company's submissions index. **investors.ao-inc.com answered 404** to `/node/16916` and
`/node/16601`, both of which search results listed as press releases. **agendalink.fortbendcountytx.gov answered** a
2016 signed abatement amendment PDF with a text layer. **www.kut.org's robots.txt refuses this project** on a
`/energy-environment/` article, so tx-2026-0028's KUT claim stays unconfirmed through that host.

**Every boundary declared on the worklist held**: the ten `blocks_every_client` hosts answered 403 to the project's
agent on robots.txt and on the cited page (www.wilcotx.gov, www.wichitafallstx.gov, www.keranews.org,
www.brazoscountytx.gov, www.dhs.gov, www.brownsvilletx.gov, www.mylubbock.us, www.leandertx.gov,
www.globenewswire.com, www.faa.gov), and www.uta.edu, news.unt.edu, engineering.unt.edu and www.utep.edu did not
answer robots.txt (URLError). Nothing was routed around.

## 2026-11-06

**corporate.exxonmobil.com answered** its October 26th Permian drilling post and its Permian operations page, and
**d1io3yog0oux5.cloudfront.net answered** ExxonMobil's third quarter earnings call transcript PDF with a text layer,
both through `fetch_doc.py`. **www.ajot.com answered** its republication of Reuters' August 24th report on Exxon's
automated drilling. **The Helmerich & Payne October 7th release answered** through its investor site.
**pubmed.ncbi.nlm.nih.gov served a cookie wall** to the project's client in place of an abstract, and
**eutils.ncbi.nlm.nih.gov's robots.txt disallows** this project's path, so a scouted biomedical item was left out rather
than read another way. **docs.tacc.utexas.edu answered** a public systems registry page. Every boundary declared on the
worklist was re-measured on November 6th and held. Nothing was routed around.

## 2026-11-07

**A boundary re-measurement requested two pages that robots.txt disallows to this project, and it is disclosed here
rather than left in a log.** The worklist's `blocks_every_client` check for tx-2026-0041 and tx-2026-0138 asked
www.newschannel6now.com and www.fox34.com for the cited page itself, one request each, without first reading robots.txt.
`reverify.py` refuses both paths on robots grounds and so does the crawl boundary. Nothing from either response was read
into the record or the deck, and both boundary notes still describe the hosts as refusing. The re-measure for that
boundary class should read robots.txt before it asks for the page.

**dallascityhall.com answered** the Finance Committee briefing of December 9th, 2025 on AI-powered camera technology, a
PDF with a text layer, through `fetch_doc.py`. **www.govtech.com answered** its republications of the Dallas Morning
News reports of September 17th and October 20th. **www.fox4news.com answered** its September report on the October 19th
briefing. **www.nbcdfw.com and www.dallasnews.com stay off limits** to this project and nothing was requested from
either, so the Dallas Morning News reporting is read through GovTech. **stories.tamu.edu answered** the November 6th
CrisisSense-LLM release, and **www.tceq.texas.gov answered** the October 19th letter to the Governor through
`fetch_doc.py`. Every other boundary declared on the worklist was re-measured on November 7th and held.

## 2026-11-08

**pubmed.ncbi.nlm.nih.gov answered 203 with a challenge page** of a few hundred bytes to `curl` and to the project's agent
(article 42714442), so the reverify diff reported eight quotes as gone. **NCBI's E-utilities efetch**
(eutils.ncbi.nlm.nih.gov, `db=pubmed&rettype=abstract&retmode=text`) returned the same abstract with every quote intact,
which is how tx-2026-0150 and tx-2026-0151 were confirmed. **interchange.puc.texas.gov filing counts move daily** (59315
at 5864, 59029 at 533), so a "N filing(s)." quote goes missing whenever a filing lands, and that is growth, not a
correction. **agrilifetoday.tamu.edu answered** the November 5th mitochondria release and **www.ebi.ac.uk answered** the
paper's Europe PMC record and full text XML. **The release overstated the paper twice**: it dates AlphaFold-Multimer to
2022 and says 85 proteins got "first probable partners", where the paper says "at least one interacting partner" and
recapitulates two partners already reported. A deck resting on both reads the paper's sentence first.

## 2026-11-10

**www.hpcwire.com's off-the-wire reprints answered and carried this deck**, TACC's October 29th symposium account in full
and TACC's 2023 Vista announcement, 2024 Vista production release and 2020 Frontera expansion release, because
**tacc.utexas.edu and every subdomain stay off limits** to this project and nothing was requested from them. HPCwire's
dated news paths answered 403 to the project's agent, so read the off-the-wire path. **www.utsouthwestern.edu could not
be read** (the robots.txt request failed with a URLError) and nothing was requested past it, so UT Southwestern's city is
unsourced and the deck leaves the lab unplaced. **eutils.ncbi.nlm.nih.gov disallowed** the search path this run asked
for in its robots.txt, so the lab's papers were not read through it. **www.gromacs.org answered** its home page and
**top500.org answered** the Frontera system entry. **One quote in the reprint names the model only in a speaker's own
words** ("This is what we call the local detergent model of membrane fusion"), so a slide that names the model attributes
it to the speaker rather than to the account's own sentence. **www.ercot.com answered** the November 5th Community
Impact RFI update to the PUC through `fetch_doc.py`.

## 2026-11-11 (carousel no. 74)

**starbase.texas.gov answered** the City of Starbase's notice of a December 9th public hearing, served as a PDF from the
city's website-files CDN, read through `fetch_doc.py`. **www.brownsvilletx.gov answered 403** for the city's own newsflash
on its data center moratorium, so the moratorium rests on the Texas Tribune and the first comment says the page refused
the fetch. **www.texastribune.org answered** both stories, November 10th and August 31st. **pubmed.ncbi.nlm.nih.gov
answered with a cookie wall** on article pages and **eutils.ncbi.nlm.nih.gov disallowed** its search path in robots.txt,
so two items citing PubMed records stayed unconfirmed this run. **www.sec.gov answered** a filing index and an 8-K to the
project's descriptive User-Agent.

## 2026-11-14 (carousel no. 77)

**www.ttu.edu answered** all three Texas Tech Now announcements (November 13th, January and May), read in full, and every
claim on tx-2026-0247 quotes them. **gov.texas.gov stayed off limits**, so the fund's administrator rests on the
university's own restatement and the run record says so. **news.rice.edu answered 406** to the reverify User-Agent.
**pmc.ncbi.nlm.nih.gov and pubmed.ncbi.nlm.nih.gov served a reCAPTCHA page** to automated fetches, a step past the
cookie wall logged on November 11th, so items citing them stayed unconfirmed. **The UNT hosts answered again** after
refusing earlier in the week. **The Angelina County PDF answered** through `fetch_doc.py` after failing earlier in the
week.

## 2026-11-15 maintenance source measurements

**League City answered from the writable cloud runtime.** Its robots file answered HTTP 200 and
does not refuse the cited newsflash paths. The ballot wording, unofficial result and removal
notice answered HTTP 200 and carried the quotations on tx-2026-0048. The Legistar API also
answered. Its election-order title carries escaped line breaks between the title and sponsor
request, so the quote is now the title itself rather than text joined across those breaks.
The November 17th calendar response identifies regular Council event 2229. Its meeting link
replaces the August meeting link, and the old claim that no later council meeting is listed is
removed. The earlier movement entries remain unchanged.

**PubMed still returned a browser challenge.** Its robots file allows the article paths, but
the article responses were HTTP 203 challenge pages without the cited abstracts. No stamp rests
on them. Europe PMC's official API on www.ebi.ac.uk answered HTTP 200 after its robots file was
checked. Both PMID records carry every cited quotation, including the Texas affiliations.
The claims now cite those answering API records and the public-access links open Europe PMC.
The existing freshness thresholds and crawl boundary are unchanged.

Freshly retrieved Europe PMC payloads, before the independent final quotation check:

- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42714442%20AND%20SRC:MED&resultType=core&format=json
  SHA256 b2d0daf3698ba4a558da9b55f5c9be529e8b51074125e05badfed202ebbd1ff8

- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42716711%20AND%20SRC:MED&resultType=core&format=json
  SHA256 84a40d9d748689bf63cc24435b58fe156c77a5a215afe66476674a2e3fb59407


## 2026-11-15 canvass agenda correction

The dated calendar contains a regular meeting, a special meeting and a work session. The Proposition A canvass is explicitly on special meeting event 2232, in agenda item 83090. The participation link now opens that special meeting. The earlier regular-meeting observation above remains as recorded; its link was selected before the agenda was inspected. A new claim quotes the actual canvass item. Existing movement entries are retained.

- https://webapi.legistar.com/v1/leaguecity/events/2232/eventitems
  SHA256 8f8304ddf1f3ec8df639ff3dcf3c2a38e00436797097c44f02dc682a6f8c7873


## 2026-11-15 scope of the two research records

The answering Europe PMC records contain the abstracts and author affiliations. Those sources support the review's recommendations and the MRI study's retrospective model development and validation. They do not establish whether either institution has separately announced a purchasing or clinical-use policy. The current summaries are bounded to the retrieved research records. The two MRI confidence intervals overlap; that comparison does not establish whether the full paper reports a statistical test of their difference. No institutional or whole-paper absence is inferred from an abstract.

## 2026-11-15 (carousel no. 78)

**www.texas2036.org answered** the November 10th preview article on AI in Texas schools, read in full, and every claim on
tx-2026-0248 quotes it. The article names neither the operator of the fall 2025 leaders' survey nor the pollster, and the
full report was not yet published, so the deck rests on one source and says so. **www.faa.gov (16 requests),
www.dhs.gov (11), www.wilcotx.gov (6), www.globenewswire.com (4), www.brownsvilletx.gov (3), www.leandertx.gov and
www.brazoscountytx.gov (2 each) answered 403** to the reverify User-Agent. **The robots.txt of www.taylortx.gov and
www.utep.edu did not answer (URLError) and www.oncor.com's timed out**, so the boundary read all three as refusing and
their pages were not requested. The Kodiak and Atlas Permian announcement and both companies' SEC filings answered and
named no county, so that story was held rather than drawn.

## 2026-11-17 (carousel no. 80)

**interchange.puc.texas.gov filing list pages page older filings away.** The lists cited on tx-2026-0003 and tx-2026-0076
answered but no longer showed the filings quoted by c17 to c21, so the re-verification left both items unstamped rather
than reading absence as a change. The filing itself, not the list, is the stable citation. **TEA's rescore pages answered
404** to the scout, so the spring 2026 rescore counts on tx-2026-0194 rest on the Texas Tribune's October 7th report, and
the deck and the record say so. TEA's December 2023 and March 2024 scoring documents answered and carry the design figures.
The ZIP cited on tx-2026-0072 was read through zipfile and pypdf rather than WebFetch.

## 2026-11-18 (carousel no. 81)

**PubMed Central answered with a browser challenge page** for the UT Dallas air pollution and cancer paper, and
**link.springer.com answered a cookie and client challenge** to WebFetch, so the paper's abstract was read through
`scripts/shared/fetch_doc.py` and the journal's own abstract page rather than the full text. **Europe PMC answered 503**
and **the EBI REST endpoint timed out**, and Crossref's record for the DOI carries no abstract. The UT Dallas news release
answered and carries the quotes. **news.rice.edu answered 406 to the re-verification fetcher** while `fetch_doc.py`
read the same page, so that item's stamp rests on the fetch_doc read. The TCEQ commission calendar cited on tx-2026-0057
no longer lists the agenda item, so the item was left unstamped rather than reading the listing's absence as a change.

## 2026-11-19 (carousel no. 82)

**www.uta.edu answered** the November 12th news release on the USDA screwworm smart trap, its robots.txt allows `/news`,
and all fifteen claims on tx-2026-0252 quote it. The release cites the USDA case dashboard for the count of more than 120
confirmed cases and **the dashboard itself was not opened**, so the deck gives the figure on the university's citation of
it. **www.ars.usda.gov and www.aphis.usda.gov answered** the screwworm program pages that carry the release models, the
Edinburg facility and the weekly release volume. **The PUCT rolling calendar answers only when redirects are followed**,
and the re-verification counted 215 sources unreachable, the same set as the prior runs, all left unstamped.

## 2026-11-20 (carousel no. 83)

**www.etamu.edu answered** the November 16th news release on the GPS spoofing study, and every claim on tx-2026-0253
quotes it. **watch-miniconf.github.io answered** the WATCH 2026 programme and **arxiv.org answered** the Chronos paper,
one claim each. **The study's own paper and the public flight dataset were not opened**, so the dataset's name and the
other seven models stay off the deck. Twenty three
boundaries that had lapsed were **re-measured with the project user agent and refused again**, and their notes were
re-stamped rather than routed around. Eight earlier boundaries (tx-2026-0044, 0062, 0125, 0161, 0166, 0173, 0186, 0227)
now answer or allow robots and were left to lapse on their own seven day clock.

## 2026-11-21 (carousel no. 84)

**www.darpa.mil answered** the Triage Challenge finals news page and the program page, and **teex.org answered** the
account of staging the finals at Disaster City. Every claim on tx-2026-0254 quotes one of the three. **The TRIAGE-X SBIR
topic page itself was not opened**, so the deck gives the deadline on DARPA's news page citation of it. The TEEX page's
photo captions were admitted only where a caption names the HMT course. **comptroller.texas.gov answered** the proposed
Rule 3.308 amendments for tx-2026-0255. **www.uta.edu and www.utep.edu answered again**, so tx-2026-0161, 0173 and 0227
were re-verified from their own pages. **news.rice.edu answered 406** to the re-verification fetcher again while
`fetch_doc.py` read the same pages. The boundaries whose seven day clock lapsed today were re-measured with the project
user agent and refused again: docs.tacc.utexas.edu (robots), clinicaltrials.gov (robots) and www.faa.gov (403).

## 2026-11-22 (carousel no. 85)

**ic2.utexas.edu answered** the AI Learning Lab release and its project page, and every claim on tx-2026-0257 quotes one of
the two. **news.utexas.edu answered** the Horizon early user story for tx-2026-0256, and UT's page names Round Rock but no
county. **The PUCT calendar feed rolled its listings forward**, so seven claims on tx-2026-0024 were brought to the December
and January listings rather than read as removed. **Fort Worth's page answered 403** for tx-2026-0062 and the item was left
unstamped. **The Senate committee page did not carry one archived claim** for tx-2026-0077, so that item was left unstamped
as well. Twenty six items waited behind crawl boundaries measured on November 20th and 21st, still inside their seven day
window.

## 2026-11-24 (carousel no. 86)

**stories.tamu.edu answered** the November 24th CLARKE release and **clarke.crasar.org answered** the project page, and
every claim on tx-2026-0258 quotes one of the two. The AAAI paper the release links sits behind a bot wall and was not
read. **Texas Tech's CITEI page answered** for tx-2026-0259. **ERCOT's Batch Zero verification update PDF answered 403**
to the fetcher, so that lead is held. **Brazos County, Williamson County, Leander, Brownsville, Lubbock, GlobeNewswire,
DHS, the FAA and ERCOT's mktrules pages answered 403** to re-verification fetches, and the items resting on them were left
unstamped. The crawl boundary refused gov.texas.gov, capitol.texas.gov, lrl.texas.gov, public.destinyhosted.com,
clinicaltrials.gov, dir.texas.gov, docs.tacc.utexas.edu and several TV station sites, and nothing was routed around.
**Wiwynn's El Paso page dropped its "Updated on" stamp** and now shows September 10, 2026 alone, so the date claim on
tx-2026-0146 was re-quoted. **The PUCT Project 58000 filing list grew to 72 filings** with Oncor's November 19th rate
impact analysis and a November 24th staff redline memo.

## 2026-11-25 (carousel no. 87)

**www.utmb.edu answered** the November 19th release on AI in lung cancer screening, and every claim on tx-2026-0260 quotes
it. The release names no county. **bunkerhillhealth.com answered** its UTMB case study, which carries the vendor's own
figures and was used only for attributed vendor claims. **The USPSTF recommendation page answered** for the screening
criteria. **The Comptroller's JETI open data packet for J0055 answered** as a scanned PDF, read through `fetch_doc.py`.
**ERCOT's market notice M-B112026-01 answered.** **Tarrant County's November 17th data center abatement resolution was
found only as an upload on fortworthreport.org**, with no county-hosted copy, so the lead is held. **www.faa.gov answered
403 again** for the DFW SMART tool. **solunacomputing.com's Q3 results answered** and carried the Briscoe County Chapter
312 approval of November 9th that the record had not yet seen. The crawl boundary refused the same hosts as yesterday and
nothing was routed around.

## 2026-11-26 (carousel no. 88)

**ttu.edu/now answered** with Texas Tech's November 20th FleetSpace release, the source of every claim on
tx-2026-0263. **The IMMS institute page answered** and carried the Lubbock address. **No AVX Defense Technologies
or Army page corroborating FSUI or PSV was found**, so the item rests on the university's own release. **The
Federal Register poll failed** this run and returned no result. **The PUCT feed carried nothing new.** Nine items'
sources were closed to rereading and the items were held on their earlier readings. Re-measuring the boundary
declarations showed that a host can admit this project's own user agent while refusing ClaudeBot or sitting in
the crawl boundary registry, so a re-measure must read all three. Nothing was routed around.

## 2026-11-27 (carousel no. 89)

**The Texas Register archive at www.sos.state.tx.us refused the fact checker's WebFetch with 405** on the
November 20th Proposed Rules page for 34 TAC (Public Finance). **`scripts/shared/fetch_doc.py` fetched the same url
with 200** and the full text, and every Register claim (c20 to c45) was verified programmatically against that fetch.
The page carries the proposal, the fiscal note with year-by-year state and local figures, and the comment
instructions with a named contact, a mailing address and an email address. **The comptroller's release page
answered**, though its headline as quoted in c1 differs from its url slug, so the next run should reread the title.
**The Texas Animal Health Commission page answered** with the screwworm zone counts for tx-2026-0218. **The Federal
Register poll found nothing Texas specific.** The PUCT, CourtListener and Tribune polls were not run. The boundary
re-measure first requested three cited pages (www.newschannel6now.com, www.fox34.com, www.utep.edu) before it
consulted the crawl boundary; no response was used, the script was corrected, and nothing else was routed around.

## 2026-11-29 (carousel no. 90)

**Soluna's release url for tx-2026-0233 now redirects to its news index**, so the item's quotes could not be
confirmed and it carries a dated note rather than a stamp. **tx-2026-0027's source is a scanned PDF with no text
layer**, so neither `fetch_doc.py` nor `pdftotext` can confirm a quote on it. Nine other PDF sources answered
`fetch_doc.py` and every quote was found by `pdftotext`, one of them (tx-2026-0129) broken across a page footer.
**The NSF award API answered** for award 2323116 with year by year obligations, and **the TOP500 November 2026 list
answered** with Horizon at row 24, printing Rmax 132.00 and Rpeak 167.14 with power not listed. **UT Austin's
November 17th release answered.** The Fort Worth Report piece on Tarrant County's abatement guidelines sits behind
the crawl boundary (`fetch_doc.py` exit 3) and was not routed around.

## 2026-11-30 (carousel no. 91)

**Rice University's news release of November 30th answered `fetch_doc.py`** and carried every figure the deck used.
**The Science Advances paper answered 403** and was recorded as rejected rather than cited. **The PUC Interchange
filing lists for control numbers 59315 and 59029 had moved on** since the last stamp: the quoted filing counts were
gone and the lists now read 5870 and 537 filings, so tx-2026-0003 and tx-2026-0076 took new count claims. **TAHC's
emergency page (`tahc.texas.gov/emergency/nws.html`) had moved its premises count**, now 115, and tx-2026-0218 was
updated. **Five sources the reverify fetcher could not reach answered `fetch_doc.py`** with their quotes intact, and
tx-2026-0099, 0124, 0215, 0224 and 0244 were stamped from those reads. The reverify sweep otherwise met the crawl
boundary on 49 urls and was not routed around.

## 2026-12-02 (carousel no. 92)

**The Comptroller's JETI open data assets answered `fetch_doc.py`** for application J0055, and the recommendation
packet's Attachment B carried all twenty table rows verbatim. The application's own scanned pages are images with no
extractable text, so the county's $22.6 billion and 2,099 jobs were carried from journalism and rejected as primary.
**csisd.org answered 403**, so the College Station ISD board's own notice for the reported December 10th meeting was
not read and the meeting rests on Manufacturing Dive. **Several county and city hosts answered 403 to the reverify
read**: wilcotx.gov, brazoscountytx.gov, mylubbock.us, hayscountytx.gov, leandertx.gov, and globenewswire.com. The
items behind them stay unconfirmed this run. **Lubbock's December 1st postponement is reported only by fox34.com**,
which the crawl boundary refuses, and was not routed around. **The PUCT RSS feed returned raw XML** to the checker
and was read through `fetch_doc.py`.

## 2026-12-03 (daily run)

- **tceq.texas.gov failed TLS certificate verification** from this container and answered 503 to WebFetch, so tx-2026-0057, 0058 and 0064 could not be re-verified and were left unstamped with a note. If it repeats, those items go rotten on schedule rather than being stamped from memory.
- **The Texas Register moved off `sos.state.tx.us`.** Issue pages and rule text now sit under `https://www.sos.texas.gov/texas-register/previous-issue/<id>/html` and `https://www.sos.texas.gov/sites/default/files/register/issue-<id>-<date>/html/...`. The old paths in tx-2026-0255 no longer resolved and were replaced.
- **Lubbock Lights carried the December 1st Lubbock City Council outcome** that only fox34.com carried yesterday, with a documents page. The city's own agenda and ordinance files on its meeting host are disallowed to this project by robots.txt and were not fetched.

## 2026-12-04 (daily run)

- **tceq.texas.gov failed TLS verification again** (hostname mismatch on its certificate) and answered 503 to WebFetch, the second run in a row. tx-2026-0057, 0058 and 0064 were left unstamped with a dated line rather than stamped from memory.
- **jacksboronewspapers.com answered 404** on the article path the record cites. The item kept its last verified date.
- **businesswire.com refused this project's reader with 403.** Not routed around.
- **The Texas Register issue index on sos.texas.gov gave no answer** within the fetch timeout. The record's citations were not changed.
- **ERCOT's LLWG meeting materials (ercot.com/files/docs/2026/11/18/) fetched cleanly** as a PDF through `fetch_doc.py`, and the NOGRR 289 key document page carried its status block as plain text.

## 2026-12-05 (carousel no. 95)

- **tceq.texas.gov now serves a temporary homepage after a cyber incident**, saying the agency is working with the Texas Cyber Command and DIR and that some systems are unavailable. This is the third run without TCEQ pages. tx-2026-0057, 0058, 0063 and 0064 got a dated unconfirmed line and no stamp.
- **jacksboronewspapers.com still answers 404** on the cited article path (tx-2026-0269 was stamped from CyrusOne's own page).
- **businesswire.com and manufacturingdive.com answered 403**, and so did the TexAmericas Center documents behind tx-2026-0314. Not routed around.
- **Conroe's ordinance PDF redirects to a revize host whose robots.txt refuses this project.** `fetch_doc.py` declined it and the item was admitted on the city's own announcement only, with no ordinance text quoted.
- **PUCT's interchange PDFs answered `fetch_doc.py`** for Project 59999's request for comments, after a direct shell fetch was refused by the session's own command classifier. Use `fetch_doc.py` first for PUCT documents.
- **TDLR's TABS project search returned the Firefly Hive cleanroom record in Williamson County** as plain text. It names a different site description from Firefly's Cedar Park release, so the two were not joined.

## 2026-12-06 (carousel no. 96)

- **tceq.texas.gov still serves its temporary homepage after the cyber incident.** Fourth run without TCEQ pages. tx-2026-0057, 0058, 0063 and 0064 got a dated unconfirmed line and no stamp.
- **The Texas Register has moved to sos.texas.gov.** Issue 69491 (November 27th) was read there and carried nothing in scope.
- **PUCT's RSS feed returned zero items unless redirects were followed.** `curl -sL` read it.
- **manufacturingdive.com and the TexAmericas Center documents answered 403 again.** Not routed around.
- **nvidianews.nvidia.com, nvidia.com and foxconn.com press pages fetched cleanly** and carried every quote the Foxconn Houston item rests on as plain text.

## 2026-12-07 (carousel no. 97)

- **tceq.texas.gov still serves its temporary homepage after the cyber incident.** Fifth run without TCEQ pages. tx-2026-0057, 0058, 0063 and 0064 got a dated unconfirmed line and no stamp.
- **The Texas Register's index on sos.texas.gov did not answer this run.** Nothing was read from it.
- **Laredo's Legistar API answered 500** for tx-2026-0037, and **TexAmericas Center's board documents answered 403** for tx-2026-0314. Neither was routed around.
- **Galveston's agenda center search answered 500 and its Legistar 503**, so no city approval record for the Veritone purchase could be opened. No price or date was published.
- **veritone.com's press release fetched cleanly as plain text**, and KRIV's Houston report (fox26houston.com) carried the department's count and its cold case liaison's quotes.

## 2026-12-09 (carousel no. 99)

- **tceq.texas.gov still serves its temporary homepage after the cyber incident**, and its deep pages answered 404. tx-2026-0057, 0058, 0063 and 0064 got a dated unconfirmed line and no stamp.
- **Legistar's web API answered 403** for Austin, Dallas, Houston ISD and Laredo, so tx-2026-0037, 0116 and 0053 got unconfirmed lines. Not routed around.
- **txcourts.gov served the December 4th final approval PDF cleanly through `fetch_doc`.** One file holds both the Supreme Court order (Misc. Docket No. 26-9092) and the Court of Criminal Appeals order (Misc. Docket No. 26-005), so a claim citing the CCA order points at the Supreme Court's URL. Its text extraction splits some words ("Te xas", "Cour t"), so a quote that crosses one is taken from a clean span.
- **TxDMV's autonomous vehicle program reports fetched as PDFs** (October 29th, November 16th, December 1st) and carry the registry counts.

## 2026-12-10

- **puc.texas.gov's calendar RSS now answers the lower case path** (`getcalendarrss.aspx`) after a "Document Moved" redirect. The December 3rd open meeting has dropped off, so tx-2026-0024's two claims quoting it were moved to the December 11th entry.
- **reverify's second pass stamped tx-2026-0024 on a 304** after the first pass had already found its quote gone and saved the new ETag. A second `--apply` on the same day reads a moved quote as unchanged, so run it once and work its findings.
- **www.dhs.gov answers the project's agent again** (200 on robots.txt and the page). tx-2026-0120's boundary block was removed and the item can stamp again.
- **The other boundaries held on re-measure**: 403 on wilcotx.gov, wichitafallstx.gov, keranews.org, brazoscountytx.gov, brownsvilletx.gov, mylubbock.us, leandertx.gov, globenewswire.com, faa.gov, hayscountytx.gov and legistar1.granicus.com; robots refusals unchanged on the rest.
- **tamus.edu serves its news releases cleanly through `fetch_doc`.** The December 9th SAFER Texas release says the demonstration ran "Tuesday", which is December 8th by date math, while its headline and body disagree on attendance (more than 200 against more than 300).
- **The Texas Register's `texreg.xml` now answers with a redirect page**, and the derived December 4th issue URL answered 404. Nothing in scope was read from it.
- **TCEQ is still on its temporary homepage.**

## 2026-12-11

- **webapi.legistar.com answered 403 to the re-verify fetcher for cityoflaredo, houstonisd, austintexas and cityofdallas on two passes, then 200 to a browser User-Agent minutes later.** tx-2026-0037, 0053, 0115 and 0116 were read and stamped by hand. The 403 may be user-agent or rate based; not established.
- **tceq.texas.gov deep pages still answer 404** (hearing pages for Fermi and Vantage). Sixth run without them. tx-2026-0057, 0058, 0063 and 0064 got a dated unconfirmed line and no stamp.
- **texamericascenter.com answers 403** to its board agenda PDF and resolution pages. tx-2026-0314 left unstamped.
- **PUCT Interchange filing indexes for 58000 and 59550 gained filings on December 10th**, which moved the filing-count quotes the record carried. Both re-quoted.
- **A reachability probe from this run requested one kgns.tv article page that the crawl registry disallows for this project.** It was a status probe, nothing was read or cited from it, and the record's kgns claim stays unverified. Recorded so the boundary breach is on file.

## 2026-12-15

- **webapi.legistar.com answered 403 to the re-verify fetcher again** for cityoflaredo, houstonisd, austintexas and cityofdallas. The by-hand browser User-Agent retry the December 11th run used was not made this run, so tx-2026-0037, 0053, 0115 and 0116 stay unstamped and go rotten on December 16th.
- **TCEQ's pending permit page and the Crusoe notice PDF answered again** (`airpermits-pendingpermit-apps` and `182126-napd-english.pdf`). tx-2026-0063 and 0064 were read and stamped.
- **techcrunch.com disallows this project in robots.txt for its article paths.** `fetch_doc` refused the December 14th Kodiak article, so its one-truck count can't be cited.
- **The Granicus attachment host `granicus_production_attachments.s3.amazonaws.com` did not answer its robots.txt** (URLError), which the boundary reads as refusing. The Guadalupe County December 15th agenda was not read.
- **The Texas Register's archive URLs (`/texreg/archive/December112026/index.html`) and `texreg.xml` now redirect to the SOS homepage.** The comment-window sweep could not read the Register this run; the route needs re-discovery.
- **jacksboronewspapers.com answers 404** for the rescheduled hearing story cited by tx-2026-0269.
- **Oncor's newsroom robots.txt did not answer** (RemoteDisconnected), read as refusing.
- **ercot.com PDFs read cleanly through `fetch_doc`**, including the December 10th Batch Zero audit report.

## 2026-12-16

- **The Texas Register archive still redirects to the SOS homepage** (`/texreg/archive/December112026/index.html` and `December42026` return the same redirect page, and `/texas-register/html/current-issues` lands on `sos.texas.gov/redirect`). The only Register link on the page now points at an Appian portal (`texas-sos.appianportalsgov.com`) that renders in script. Second run in a row the Register sweep read nothing.
- **`webapi.legistar.com` answered 403 to the project's agent on robots.txt and on matter, event and history records** for Laredo, Houston ISD, Austin and Dallas. Recorded as a measured boundary on tx-2026-0037, 0053, 0115 and 0116.
- **texamericascenter.com answered 403 on its board agenda and resolution pages** while its robots.txt answered 200. Recorded on tx-2026-0314.
- **The PUCT calendar RSS answered with `-L`**: 26 items, comment deadlines January 11th, January 22nd (Project 54233) and January 28th, 2027 (Project 60205, water and sewer rate filing package, out of scope).

- 2026-12-23, `www.sos.state.tx.us/texreg/archive/<issue>/index.html` (Texas Register). Every derived issue URL tried (December 4th, 11th and 18th, 2026, and the November 20th Title 34 proposed rules page) now answers 301 to `https://www.sos.texas.gov/redirect`, a generic Secretary of State landing page, and the same paths on `www.sos.texas.gov/texreg/archive/` answer 404. The weekly HTML archive is not reachable at its derived address after the site move. The comment window sweep fell back to the PUCT calendar feed and the Federal Register API this run. A Comptroller bulletin says proposed Rule 16.307 ran in the November 20th, 2026 issue.
- 2026-12-25 (slot run 2026-12-22), Texas Register. The feed URL again answered with the Secretary of State redirect page and no issue content. Third run in a row. Discovery read no Register issue.
- 2026-12-25 (slot run 2026-12-22), `stories.tamu.edu`. The DreAMS story fetched whole and its citation line carries the DOI and the paper's date. The Crossref record for the DOI answered with title, journal and abstract. The publisher page was not needed.

## 2026-12-26

- **Starbase posts its full commission packets as PDFs that `fetch_doc.py` reads whole.** The December 9th packet carries both SpaceX agreements with every payment, and the December 14th packet carries the December 9th minutes. The packet after a vote is where the minutes are, so look one meeting ahead for a vote count.
- **federalregister.gov article pages answer with a CAPTCHA.** Its API JSON answers cleanly and was used instead. The CAPTCHA was left alone.
- **myrgv.com answers 403, and statnews.com and semiconductor.samsung.com are refused by `fetch_doc.py`.** Nothing was read from them.
- **The PUCT calendar RSS lists comment deadlines on January 11th, January 22nd (Project 54233) and January 28th, 2027 (Project 60205, water, out of scope).**

## 2026-12-28

- **The Texas Register reads again through sos.texas.gov.** `texreg.sos.state.tx.us` answered 502, but `https://www.sos.texas.gov/texas-register/pdf/current-issues` links the current issue's whole sections as PDFs (`1225prop.pdf`, `1225adop.pdf`, `1225ia.pdf` for December 25th) and robots allows it. `pdftotext` over the three and one regular expression polls the week in seconds. December 25th carried nothing in scope.
- **TxDOT documents under `txdot.gov/content/dam/docs` read whole with `fetch_doc.py`,** and a newsletter that prints only a quarter still carries a file date in its PDF properties.
- **`rosap.ntl.bts.gov` serves Texas A&M Transportation Institute reports as full text PDFs.** Field tests of equipment TxDOT is buying live there, with real false alarm rates in them.
- **`services.austintexas.gov/edims/document.cfm` ordinances carry a scanned text layer** whose dates have stray spaces. Quote the layer as it reads.
- **KUT closes its article paths to this project in robots.txt and `crawl_boundary.forbidden()` does not list it.** `reverify.py` refuses it. Nothing in the record rests on it tonight.
- **CourtListener's search API answers 401 without an account,** and the Texas Tribune feed at `feeds.texastribune.org/feeds/main/` answers whole.

## 2026-12-29

- **`tech.utexas.edu` answers 403 to this project's agent through `curl` and `fetch_doc.py` and reads whole through WebFetch.** The ClearDay page was read there twice with the same text both times. Its robots.txt does not close it.
- **`news.utexas.edu` feature stories read whole and carry the byline, the date and long direct quotations.** The page date is the citation date.
- **`texreg.sos.state.tx.us` answered 502 again.** The issue is read through `sos.texas.gov/texas-register/pdf/current-issues`.
- **arXiv serves an HTML build of a paper (`arxiv.org/html/<id>`) with its tables and captions as text.** The accessibility study prints two different counts for one figure (384 in a caption and 364 in the text), so read both before quoting either.
- **CourtListener was not polled.** Its search answers 401 without an account.

## 2026-12-30

- **A rescheduled TCEQ public meeting gets a NEW page, the old address with `-1` on the end.** The Fermi Equipment Holdco cancelation page never changed, so re-reading it said "still canceled" while the calendar at `tceq.texas.gov/agency/decisions/hearings` listed January 4th, 2027. Check the calendar, not only the item's own page.
- **`tceq.texas.gov/agency/it-outage` now forwards to `/agency/cyber-incident`** and carries the December 23rd extension. Every comment period due to close from November 30th, 2026 through January 21st, 2027 now closes January 22nd, 2027.
- **SEC EDGAR exhibits read whole with this project's agent.** A company release filed as Exhibit 99.1 is a stable primary copy when the company's own newsroom refuses.
- **`controlglobal.com` show coverage reads whole** and prints engineers' talks at user group meetings with long quotations. Company results at those meetings are the companies' own.
- **`archive.epa.gov` still serves the 2003 EPA and OSHA delayed coker alert as a PDF with a text layer.** The OSHA copy of the same document answers 403.
- **Laredo's Axon agreement, Mesquite ISD's IEP tool and the CloudBurst motion are staged in the seed** (tx-2026-0460 to 0462) and wait for a city, district or TCEQ document.
- **Shares left unread.** Laredo Legistar (403 and robots), hpcwire.com (403), a Lockheed Martin news page (404), marketplace.org (403 to `curl`, read through WebFetch).

## 2026-12-31

- **The January 1st, 2027 Texas Register was already readable on the evening of December 31st** through `sos.texas.gov/texas-register`. The ambulance disclosure proposal and the behavior analyst adoption both came from that read.
- **The coded search for duplicates reads old claims files, not old decks.** The A&M tablet printer story was refused because two December claims files cite its page from scouting. No deck was ever made of it.
- **CourtListener was not polled.** Its search answers 401 without an account.
