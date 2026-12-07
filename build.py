# Builds the static site. Edit text here, run: python3 build.py
import pathlib
CB=pathlib.Path("../cbscript.txt").read_text() if pathlib.Path("../cbscript.txt").exists() else pathlib.Path("callback.script").read_text()
pathlib.Path("callback.script").write_text(CB)
APP="ShelfCast"
REPO="https://github.com/freelancermeer/shelfcast/issues"
NAV=[("index.html","Home"),("how-it-works.html","How it works"),("privacy.html","Privacy"),("terms.html","Terms"),("contact.html","Contact")]
SITES="our own content websites (blogs, guides and articles) and our own online stores"
def page(fn,title,body):
    nav="".join(f'<a href="{h}"{" class=on" if h==fn else ""}>{t}</a>' for h,t in NAV)
    pathlib.Path(fn).write_text(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · {APP}</title><meta name="description" content="{APP}: internal tool that publishes and manages Pins for {SITES} on our own Pinterest accounts."><link rel="icon" href="icon.svg"><link rel="stylesheet" href="style.css"></head><body>
<header><div class="wrap"><a class="brand" href="index.html"><img src="icon.svg" alt="">ShelfCast</a><nav>{nav}</nav></div></header>
{body}
<footer><div class="wrap"><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Use</a><a href="data-deletion.html">Data deletion</a><a href="contact.html">Contact</a><div style="margin-top:10px">© 2026 ShelfCast. Not affiliated with or endorsed by Pinterest.</div></div></footer>
</body></html>''')
def doc(fn,title,inner): page(fn,title,f'<div class="wrap"><div class="doc">{inner}</div></div>')

page("index.html","Home",f'''
<div class="hero"><div class="wrap"><h1>One place to publish and manage our Pins.</h1>
<p>{APP} is our in-house publishing tool. It runs locally on our team's computers. We connect our own Pinterest accounts and use it to publish, schedule, update and remove Pins for {SITES}. Every Pin links back to the matching product page or article.</p>
<a class="btn" href="how-it-works.html">See how it works</a></div></div>
<section><div class="wrap"><h2>What the app does</h2><div class="grid">
<div class="card"><h3>Connect our accounts</h3><p>Each of our Pinterest accounts is connected through Pinterest's own OAuth consent screen. We never see or store passwords.</p></div>
<div class="card"><h3>Store products</h3><p>Pins of product and lifestyle images from our online stores, linking to the product page.</p></div>
<div class="card"><h3>Content websites</h3><p>Pins for the articles, guides and recipes on our content websites, linking to the article.</p></div>
<div class="card"><h3>Schedule calmly</h3><p>Pins are spread out over the day at a moderate pace — no bursts, no spam, no duplicates.</p></div>
<div class="card"><h3>Organise boards</h3><p>Reads our boards and creates new ones for a topic or product category, so every Pin lands on a matching board.</p></div>
<div class="card"><h3>Keep Pins accurate</h3><p>Updates or deletes our own Pins when a product sells out, a price or page changes, or an article is removed.</p></div>
</div></div></section>
<section style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)"><div class="wrap"><h2>Who uses it</h2>
<p>Only the ShelfCast team, for the Pinterest accounts of {SITES}. The app is not offered to the public, does not access other Pinners' Pins or boards, and does not run ads.</p></div></section>''')

page("how-it-works.html","How it works",f'''<div class="wrap"><div class="doc"><h1>How it works</h1>
<ol class="steps">
<li><b>Connect an account.</b> A team member clicks “Connect Pinterest” and signs in to one of our own Pinterest accounts. Pinterest shows its consent screen listing the requested permissions; we press “Allow”. We repeat this for each of our accounts (one per store or content website).</li>
<li><b>Authorize.</b> Pinterest sends us back to the tool's callback address on the team member's computer (<code>http://localhost:8765/callback</code>) with a one-time code, which the tool exchanges for an access token over HTTPS. The app secret and tokens never reach the browser.</li>
<li><b>Choose boards.</b> The tool lists the boards on that account, and can create a new board for a product category or content topic.</li>
<li><b>Prepare Pins.</b> For a store: a product image, title, description and the product-page link. For a content website: an article image, title, description and the article link.</li>
<li><b>Schedule.</b> The tool creates each Pin at its scheduled time, spaced out through the day.</li>
<li><b>Maintain.</b> When a product sells out, a page moves or an article is removed, the tool updates or deletes our own Pin so nothing points to a dead page.</li>
<li><b>Disconnect any time.</b> Removing the app in Pinterest settings revokes access immediately; we then delete the stored token.</li></ol>
<h2>Permissions requested</h2><ul><li><code>user_accounts:read</code> — show which of our accounts is connected.</li><li><code>boards:read</code>, <code>boards:write</code> — list our boards and create boards for a category or topic.</li><li><code>pins:read</code>, <code>pins:write</code> — avoid duplicates, create Pins, and update or delete our own Pins.</li></ul>
<h2>Posting rules we follow</h2><ul><li>Only images and content we own or have the right to use.</li><li>Moderate daily volume, spaced out over time; no duplicate Pins.</li><li>Accurate titles and descriptions; every link goes to the matching product page or article on our own websites.</li><li>Pinterest's Developer Guidelines and Community Guidelines.</li></ul></div></div>''')

doc("privacy.html","Privacy Policy",f'''<h1>Privacy Policy</h1><p class="meta">Last updated: December 8, 2026</p>
<p>This policy explains how {APP} (“the app”) handles data. The app is used only by ShelfCast for the Pinterest accounts of {SITES}.</p>
<h2>Data we access</h2><ul><li>Basic account information (username, account ID) of the Pinterest accounts we connect.</li><li>Boards and Pins on those same accounts, so we can choose a board, avoid duplicates, and update or delete our own Pins.</li><li>OAuth access and refresh tokens issued by Pinterest.</li></ul>
<h2>How we use it</h2><p>Only to create, schedule, update and delete Pins and boards on our own accounts. We do not access other Pinterest users' data, and we do not sell, rent or share data with third parties. We do not use Pinterest data for advertising or profiling.</p>
<h2>Storage and security</h2><p>Tokens and settings are stored privately on our own computers and servers with access limited to our team, and are sent only to the official Pinterest API over HTTPS.</p>
<h2>Retention</h2><p>We keep data only while an account is connected. See <a href="data-deletion.html">Data deletion</a> for how access is removed.</p>
<h2>Cookies</h2><p>This website sets no cookies and uses no analytics or trackers.</p>
<h2>Contact</h2><p>Questions or requests: <a href="{REPO}">open a request</a> or see <a href="contact.html">Contact</a>.</p>
<h2>Changes</h2><p>We may update this policy; the date above shows the latest version.</p>''')

doc("terms.html","Terms of Use",f'''<h1>Terms of Use</h1><p class="meta">Last updated: December 8, 2026</p>
<p>{APP} is an internal tool used only by ShelfCast for {SITES}. It is not offered to the public.</p>
<h2>Acceptable use</h2><ul><li>We post only content we own or have the right to use, at a moderate pace, and never spam.</li><li>Use of Pinterest through the app follows Pinterest's Terms of Service, Developer Guidelines and Community Guidelines.</li></ul>
<h2>No warranty</h2><p>The tool is provided as is for internal use.</p><h2>Changes</h2><p>We may update these terms; the date above shows the latest version.</p>''')

doc("data-deletion.html","Data deletion",f'''<h1>Data deletion</h1><p class="meta">Last updated: December 8, 2026</p>
<ol><li>In Pinterest, open <b>Settings → Security and logins → Apps</b> and remove <b>{APP}</b>. This revokes the app's access at once.</li>
<li>We delete the stored token and account settings for that account within 7 days.</li>
<li>To ask for deletion directly, <a href="{REPO}">open a request</a>; we confirm when it is done.</li></ol>
<p>Pins already published stay on the boards; they can be deleted in Pinterest at any time.</p>''')

doc("contact.html","Contact",f'''<h1>Contact</h1><p>ShelfCast — internal tools team.</p>
<p>For support, privacy or data-deletion requests, <a href="{REPO}">open a request on our support page</a>. We reply within 2 business days.</p>''')

page("callback.html","Connecting",'<div class="wrap"><div class="doc" id="box"><h1>Connecting to Pinterest…</h1><p>Please wait.</p></div></div>\n'+CB)
