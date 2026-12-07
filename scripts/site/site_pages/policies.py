"""Public information about the site's contact and question routes."""
from site_context import *


def privacy_page(today: str) -> str:
    body = """
<h1>Privacy</h1>
<div class="prose">
  <p>Texas AI Docket publishes a public record and operates the contact forms and Scanner on this site.</p>
  <p>This page explains what happens when a reader sends information. Public records and private enquiries are handled separately.</p>
  <h2>Messages and service enquiries</h2>
  <p>The forms send the details entered to the desk through FormSubmit. These can include a name, company, email address and message.</p>
  <p>The desk uses those details to read the enquiry and respond. A reply address is optional in the general contact form.</p>
  <p>FormSubmit processes submissions and keeps a temporary submission archive under its own policy. Delivered messages also remain in the desk's Google-hosted inbox.</p>
  <p>See <a href="https://formsubmit.co/privacy.pdf">FormSubmit's privacy policy</a> and <a href="https://policies.google.com/privacy">Google's privacy policy</a>.</p>
  <p>Ask feedback uses the same route. A reader can choose whether to attach the last question and answer before submitting feedback.</p>
  <h2 id="email">The email list</h2>
  <p>The signup form sends the email address entered to Buttondown, which hosts the list. Buttondown emails a link to confirm before anything else arrives.</p>
  <p>Every email carries an unsubscribe link. See <a href="https://buttondown.com/legal/privacy">Buttondown's privacy policy</a>.</p>
  <h2 id="scanner">Scanner requests</h2>
  <p>Scanner receives the website and any optional details submitted with a request. It also records connection information for abuse prevention.</p>
  <p>Cloudflare stores request details and progress. An automated research process reads public business information to prepare the report.</p>
  <p>The research process uses AI services. The free-text note is held for a person to read and is not passed into the automated trigger.</p>
  <p>Request details are not added to the public Docket. The progress link acts as an access key, so share it only with intended readers.</p>
  <p>A report can be prepared as an email draft for a person to review. Requesting a scan does not automatically send that email.</p>
  <h2 id="ask">Questions to Ask</h2>
  <p>Typing a question does not send it. Submitting sends the question and the current conversation through Cloudflare.</p>
  <p>Questions that need a generated answer are processed by Anthropic alongside relevant public records. Answers may be cached for reuse.</p>
  <p>Cloudflare may also process the question to rank relevant records. Usage counters and a salted connection identifier help limit automated abuse.</p>
  <p>Keep confidential information and personal details out of questions. A cached answer can be returned to another reader asking the same question.</p>
  <p>See <a href="https://www.anthropic.com/legal/privacy">Anthropic's privacy policy</a> and <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare's privacy policy</a>.</p>
  <h2>Browser storage and other services</h2>
  <p>Scanner uses temporary browser storage to help a reader resume a request. Cloudflare Turnstile processes connection and browser information for its human check.</p>
  <p>Dictation uses the browser's speech service when available. That service may process audio remotely under the browser provider's privacy practices.</p>
  <p>The site does not install advertising or visitor-tracking analytics. Hosting and form providers can keep operational logs under their own policies.</p>
  <p>Booking links open Calendly. Social links open their respective services. Those services apply their own privacy practices after a reader follows the link.</p>
  <h2>Retention and deletion</h2>
  <p>Contact messages and Scanner reports are kept until manually deleted. There is no fixed automatic deletion schedule for those records.</p>
  <p>Provider archives and backups follow the provider's own retention practices. Deleting a message from the desk does not automatically remove every provider copy.</p>
  <p>To ask what is held or request a correction or deletion, <a href="../services/#start">contact the desk</a>.</p>
  <p>Describe the request and give an email address for the response. Avoid including sensitive documents in the initial message.</p>
</div>
"""
    return page(title=f"Privacy · {SITE_NAME}", desc="How Texas AI Docket handles contact messages, the email list, Scanner requests and Ask questions, including retention and requests for deletion.", body=body, depth=1, active=None, today=today, canonical="privacy/")


def services_thanks_page(today: str) -> str:
    return page(title=f"Thank you · {SITE_NAME}",
                desc="The next step after contacting the Texas AI Docket desk about a business enquiry or a question about the record.",
                body='''<h1>Thank you for getting in touch.</h1>
<div class="prose"><p>The desk replies to the email address supplied with the message.</p>
<p><a href="../">Return to Services</a> or <a href="../../record/">explore the Docket</a>.</p></div>''',
                depth=2, active="services/", today=today, canonical="services/thanks/")


def subscribe_page(today: str) -> str:
    body = f"""
<div class="signuppage">
<h1>Texas AI Docket by email</h1>
<div class="prose">
  <p>How Texas government, schools and business are putting AI to work, from the public record.</p>
  <p>Enter an email address and confirm from the email that arrives. Unsubscribe any time from any email.</p>
</div>
{subscribe_form("page")}
</div>
"""
    return page(title=f"Email list · {SITE_NAME}",
                desc="Get Texas AI Docket by email. New Texas AI stories from the public record, with an unsubscribe link in every email.",
                body=body, depth=1, active=None, today=today, canonical="subscribe/")


# THE TRUST PAGES, December 7th, 2026. A news reader and a search engine both look for how a
# publisher checks what it prints, how to report an error, and who owns it. The record already
# did all three and said so nowhere a reader would look. These pages state only what the daily
# routine (`prompts/daily_routine.md`) and the build actually do. They invent no policy, no
# staff and no promise the machinery does not keep.
def standards_page(today: str) -> str:
    body = """
<article class="prose">
<h1>Editorial standards</h1>
<p>Texas AI Docket is a public record of decisions about artificial intelligence in Texas. These are the rules every entry and every article is held to before it is published.</p>
<h2>What goes on the record</h2>
<p>An entry is a decision by a public body or a document in the public record. Agency rules and local votes qualify. So do court filings, public contracts, permits and bills. Each entry names the counties it touches or is marked statewide.</p>
<h2>Every fact has a source</h2>
<p>Every claim carries the exact words of a source and the address it was read from. A fact with no quoted source is not published.</p>
<p>At least one source behind every entry is primary. That means the filing, the statute, the docket or the agency's own page. News reports help find a decision and confirm it. An entry that rests on news reports alone is held until a primary source turns up.</p>
<h2>How a story is checked</h2>
<p>Before a story is published every source is fetched again. Each quote is compared with its source word for word. Each figure is checked against the source too. A claim that can't be confirmed is dropped.</p>
<h2>Numbers</h2>
<p>A figure on this site is quoted from a source or computed by code from the record. The build stops when a page prints a number that traces to neither.</p>
<h2>Keeping the record current</h2>
<p>Entries are checked again on a schedule. The check confirms that each quoted passage is still on its source page. When a decision moves, the change is logged with its date on the entry's own page.</p>
<p>Entries are never deleted. A decision that is settled or abandoned changes status and keeps its history.</p>
<h2>What the record leaves out</h2>
<p>When a fact is not public the page names what is missing instead of filling it with an estimate. The record respects each site's robots.txt and does not route around it.</p>
<p>To report an error, see <a href="../corrections/">corrections</a>.</p>
</article>
"""
    return page(title=f"Editorial standards · {SITE_NAME}",
                desc="How Texas AI Docket sources and checks every entry and story, from quoted primary sources to computed figures and scheduled rechecks.",
                body=body, depth=1, active=None, today=today, canonical="standards/",
                extra_ld=[schema.breadcrumbs(SCHEMA_CTX, [(SITE_NAME, ""),
                                                           ("Editorial standards", "standards/")])])


def corrections_page(today: str) -> str:
    body = """
<article class="prose">
<h1>Corrections</h1>
<p>Texas AI Docket wants to know when something on it is wrong.</p>
<h2>How to report an error</h2>
<p>Use the <a href="../services/#start">contact form</a>. Name the page and what is wrong. A link to a source that shows the right fact helps most.</p>
<p>Every article also ends with a link to suggest a correction. A report reaches the same desk that publishes the record.</p>
<h2>What a change looks like</h2>
<p>When an entry in the record changes, its page logs the change with its date under How this decision moved. Entries are never deleted, so the earlier state stays on the record.</p>
<p>The rules every entry is held to are on the <a href="../standards/">editorial standards</a> page.</p>
</article>
"""
    return page(title=f"Corrections · {SITE_NAME}",
                desc="How to report an error on Texas AI Docket and how a change to an entry in the record is logged with its date.",
                body=body, depth=1, active=None, today=today, canonical="corrections/",
                extra_ld=[schema.breadcrumbs(SCHEMA_CTX, [(SITE_NAME, ""),
                                                           ("Corrections", "corrections/")])])

