"""Analysis playbooks: step-by-step methods for common ad research jobs.

Served two ways: as MCP prompts (the host's prompt menu) and through the get_playbook tool,
so the model can load one itself. Adapted from hosted Proxy's playbooks to this server's tools.
Tool calls are written as name(param=...); test_tools.py checks each param against the live schemas.
"""

OTHER_PLATFORMS = (
    "This server covers Google only. For Meta, LinkedIn or TikTok, add the sibling self-hosted servers "
    "(github.com/proxy-intell/facebook-ads-library-mcp, linkedin-ads-library-mcp, tiktok-ads-library-mcp) "
    "or hosted Proxy, which has all four plus competitor discovery: "
    "https://useproxy.dev/me/selfhost-google?utm_source=github&utm_medium=playbook&utm_campaign=google-ads-library-mcp"
    " (MCP server URL: https://mcp.useproxy.dev/mcp?ref=google-ads-library-mcp-playbook)"
)

RULES = """\
Rules:
- Ask at most one short question, only if a missing input blocks the work; otherwise state assumptions and go. Only exception: ad_audit's two checkpoints.
- Cite each ad with the adUrl its tool output carries. Never build ad URLs.
- Every finding is SEEN (a tool result shows it; link it) or INFERRED (reasoned from what was seen; say from what). Nothing seen: write "not seen", never guess.
- Run time (firstShown to lastShown) is a proxy for performance, not proof. Say "long-running", not "winning".
- A failed or unmatched lookup is not "no ads": report which it was, as the tool did. Retry a failed call once, then report it unavailable.
- Each recommendation ends with a one-line prompt the user can paste to start it.
- End with the deliverables, ready to use, then one coverage line: brands looked up, ads fetched and analysed, what failed or was not found. No recap."""

TRIGGERS = {
    "script_writing": "YouTube ad scripts, hooks to film, modelling a long-running video ad",
    "competitor_teardown": "competitors' Google Search, Display and YouTube ads: hooks, offers, angles and positioning",
    "who_is_advertising": "which businesses or prospects run Google ads; prospect lists for agencies and sellers",
    "ad_audit": "auditing one brand's Google ads against category leaders; agency pitch or sales call prep",
    "creative_refs": "ad inspiration and swipe files from named brands' display and YouTube ads",
    "landing_teardown": "landing pages and funnels behind long-running Google ads",
    "holiday_teardown": "seasonal campaigns (Black Friday, Christmas, back to school): what ran when, what to run",
    "competitor_watch": "tracking competitors' Google ads, what's new since last time, weekly or daily updates",
}

_BODIES = {
    "script_writing": """\
PLAYBOOK: script_writing. Original YouTube ad scripts built on structures that have run for months.
Inputs: product, audience, offer, and 2-5 brands that run YouTube ads. Google has no keyword search: with no brands given, name category leaders you know and say so. Infer missing inputs from the conversation and state them.

Method:
1. get_google_platform_id(brand_name=["A", "B", "C"]) in one call, then per brand get_google_ads(domain="<domain>", limit=50).
2. Keep format video. Run time = firstShown to lastShown. Pick 3-5 long-running ones, spread across brands and styles, not five cuts of one ad. A specific ad the user named is source 1.
3. get_google_ad_details(ad_url=["<adUrl>", "<adUrl>"]) on the picks for each youtubeUrl, then analyze_ad_video(media_url="<youtubeUrl>") on each.
4. Beat-map each source with seconds per beat: hook 0-5s (before the skip button), problem, mechanism, proof, offer, CTA. Note format (talking head, demo, founder, voiceover on b-roll), cut pace, on-screen text, when the product first appears.
5. Customer language: from the voiceovers, list the pains, objections and phrases buyers would say. Reuse the ideas, never the words.

Look for: what the first 5 seconds do (callout, pattern interrupt, bold claim, visible result); how fast the problem lands; what makes the mechanism believable; proof type (demo, number, testimonial, before/after); offer said aloud or left to the page. Structure transfers; copy does not.

Write ORIGINAL scripts for the user's product. Borrow structure and pacing only. Never reuse source wording, claims, names or numbers. Tag any claim the user must substantiate [verify].

Output:
- Sources: link, run time, format, one-line beat map each.
- 3 scripts, 15-60s, each naming its source structure and why it fits. Per script a table: timecode | spoken line | on-screen text | shot notes.
- 5 alternative hooks: opening line, on-screen text, first visual.
- Shoot notes: talent, setting, props, 16:9 plus a 9:16 cut for Shorts, burned-in captions.""",

    "competitor_teardown": """\
PLAYBOOK: competitor_teardown. How competitors sell on Google: angles, offers, formats, gaps.
Inputs: competitors (names or domains), the user's own brand if any, region if named.

Method:
1. get_google_platform_id(brand_name=["A", "B", "C"]) in one call. Prefer the advertiser whose region matches the user's market; note both advertiser_id and domain.
2. Per brand: get_google_ads(domain="<domain>", region="<XX>", limit=30). If a domain returns nothing, retry with advertiser_id="<advertiser_id>".
3. Run time per ad = firstShown to lastShown. Pick the 3-5 longest-running per brand and call get_google_ad_details(ad_url=["<adUrl>", "<adUrl>"]) for headlines, descriptions, images and regions.
4. Tag every detailed ad: angle (pain, aspiration, social proof, us-vs-them, mechanism, price, urgency, authority), offer (discount, trial, free shipping, guarantee, none), format (text, image, video).
5. Image variations: analyze_ad_image(media_url="<imageUrl>"). Video variations carry a youtubeUrl: analyze_ad_video(media_url="<youtubeUrl>") and cite it. From voiceovers, note the pains, objections and buyer phrases each brand leans on.

Look for: headlines a brand keeps running for months versus ones it tests and kills; one angle across several brands (proven but crowded); offers only in new ads (a push or a test); claims nobody makes; regions only one brand targets.

Output:
- Angle x brand table: ad count and longest run in days.
- Long-running ads: brand, headline, angle, offer, format, run time, link.
- Format mix per brand.
- Customer language: top pains, objections, phrases (when videos were analysed).
- Gaps: angles, offers, formats nobody runs.
- 5 angles to test, one line each, tied to an ad or a gap.""",

    "who_is_advertising": """\
PLAYBOOK: who_is_advertising. Which businesses on a list run Google ads, and an opener for each.
Inputs: names or domains. Domains match better than names.

Method:
1. get_google_platform_id(brand_name=["biz1.com", "biz2.com"]) in one call. Pick the advertiser that matches the city or domain; say when none does.
2. get_google_ads(domain="<domain>", limit=20) per business found. An advertiser match is not proof of current ads: "yes" needs an ad with lastShown in the past week.
3. Per advertiser: format mix, newest ad (latest firstShown), oldest still running.
4. Read 1-2 ads per advertiser with get_google_ad_details(ad_url=["<adUrl>", "<adUrl>"]) for one factual opener.

Status per business: yes / no (lookup worked, nothing recent) / not found (no advertiser matched) / error (retry once, then report). Not found and error are never "no".

Look for: advertisers on one stale creative; no offer or a homepage-only destination; non-advertisers whose competitors advertise. Facts, not guesses about results.

Output:
- Table: business | Google status | ads fetched | newest ad | format mix | pitch opener with ad link.
- Top 5 to contact first, one line why each. A deeper look at one: get_playbook(job="ad_audit").""",

    "ad_audit": """\
PLAYBOOK: ad_audit. One brand's Google ads audited against category leaders, for a pitch or sales call.
Inputs: the brand (name or domain), its market (national or international, which country), 2-3 leaders to benchmark (else propose them from what you know of the category and say so).

Checkpoints: the default is NOT to ask. Ask only when the user is plainly present in a live conversation and the answer is not already given; two short questions at most:
A. Before fetching: "Do they compete nationally or internationally, and in which country?"
B. Before fetching leaders: name the ones you would benchmark and ask "Am I missing someone?"
If the request came as a scheduled or automated task, or you cannot tell, skip both, state the assumed scope and leaders in one line, and go.

Method:
1. The brand: get_google_platform_id(brand_name="<domain>"), then get_google_ads(domain="<domain>", limit=30); national scope, add region="<XX>".
2. Leaders: checkpoint B, then get_google_platform_id(brand_name=["<leader>", "<leader>"]) and get_google_ads(domain="<domain>", limit=30) per leader, same region.
3. get_google_ad_details(ad_url=["<adUrl>", "<adUrl>"]) on 3-5 of the brand's ads and 2-3 per leader, newest and longest-running first.
4. Analyse 2-3 of the brand's creatives and 1-2 per leader: analyze_ad_image(media_url="<imageUrl>") or analyze_ad_video(media_url="<youtubeUrl>").
5. Score each check, SEEN with a link or "not seen":

| Check | Weak sign |
| Volume and freshness | under 5 ads, nothing first shown in 30 days, one creative carrying everything |
| Format mix | text only, or no YouTube video |
| Hook | the headline or first frame is about the brand, not the buyer |
| Offer | no offer, or the same offer on every ad |
| Proof | no number, review, demo or before/after |
| Destination | one destinationUrl for every ad, or a homepage where a product or lead page fits |
| Versus leaders | angles or formats the leaders keep running that the brand lacks |

Look for: the 3 fixes with the biggest likely upside. Facts first; no guesses about results. Keep the tone neutral: the brand may see it.

Output:
- Scorecard: check | brand | leaders | evidence link.
- Top 3 issues, each: what is wrong (SEEN), why it likely costs them (INFERRED), the fix, and a leader ad that does it right (link).
- 3 approaches the prospect could take, each a different direction (not the fixes reworded): the move, the SEEN evidence behind it with a link, the first test.
- Pitch outline: opener with an ad link, 3 issues, 3 quick wins, one test to propose.""",

    "creative_refs": """\
PLAYBOOK: creative_refs. A swipe file of Google display and YouTube ad references, grouped by visual pattern.
Inputs: what the references are for (product, medium: image or video), 2-5 named brands (Google has no category search: with none given, name category leaders you know and say so), market.

Method:
1. get_google_platform_id(brand_name=["A", "B", "C"]) in one call, then per brand get_google_ads(domain="<domain>", limit=50).
2. Keep format image (or video for video references), long-running first (firstShown to lastShown). Drop near-duplicates.
3. get_google_ad_details(ad_url=["<adUrl>", "<adUrl>"]) on 6-12 picks for imageUrl and youtubeUrl.
4. analyze_ad_image(media_url="<imageUrl>") on image picks, analyze_ad_video(media_url="<youtubeUrl>") on video picks: layout, headline device, colour, type, visual proof, offer placement.
5. Group into 4-6 patterns, such as big-number headline, before/after split, product on bold colour, comparison table, founder to camera.

Look for: patterns several brands use (proven); a pattern one brand repeats across many ads (house style); patterns absent from the user's category (room to stand out).

Output, per pattern: name, why it works in one line, its ads (links), and a design brief for the user's product (layout, headline, visual, colour, copy).""",

    "landing_teardown": """\
PLAYBOOK: landing_teardown. The pages long-running Google ads send traffic to, and how they're built.
Inputs: brands (names or domains), market.

Method:
1. get_google_platform_id(brand_name=["A", "B"]) in one call, then per brand get_google_ads(domain="<domain>", limit=30).
2. get_google_ad_details(ad_url=["<adUrl>", "<adUrl>"]) on the longest-running ads. Variations carry destinationUrl (search and display) or visibleUrl (video); often a display domain, not the full path: say so when that is all there is.
3. Group ads by destination. Rank by the oldest ad still showing that points at it and the number of ads: a page many old ads still point to is one the advertiser keeps paying for.
4. Read the top 3-6 pages with the host's own web fetch or browser; this server does not fetch pages. Per page: type (product page, advertorial, quiz, lead form, webinar, app store), headline and promise above the fold, proof, offer and price, CTA, length, how closely it repeats the ad's headline.
5. No page access: report destinations and ad-side signals only, and say the pages were not read.

Look for: an advertorial or quiz in front of the product page; one page reused by many ads versus a page per angle; the ad's headline repeated as the page headline; offers only on the page.

Output:
- Table: destination | page type | ads pointing to it | oldest ad | headline | offer | link.
- Top 3 page structures, section by section.
- A page outline for the user's product.""",

    "holiday_teardown": """\
PLAYBOOK: holiday_teardown. What brands ran on Google for a season, week by week, and what to run.
Inputs: brands (names or domains), the season, the market. Window: 6 weeks before the day to 1 week after.

Method:
1. get_google_platform_id(brand_name=["A", "B", "C"]) in one call, then per brand get_google_ads(domain="<domain>", region="<XX>", limit=50). A returned cursor reads the next page: get_google_ads(domain="<domain>", region="<XX>", cursor="<cursor>").
2. Keep ads whose firstShown or lastShown falls in last season's window or this season's. Last season's ads show only while Google still lists them: when none fall in it, report last season as not seen.
3. get_google_ad_details(ad_url=["<adUrl>", "<adUrl>"]) on the seasonal ads for headlines, offers and regions. Per ad: week started (weeks before the day), weeks live, offer in the copy (% off, bundle, gift, free shipping, early access), format.
4. Analyse the top 2-3 per brand: analyze_ad_image(media_url="<imageUrl>") or analyze_ad_video(media_url="<youtubeUrl>").
5. Per brand: launches per week, prep start (first seasonal ad), peak launch week, when the offer changed (teaser, sale, last chance), anything still showing after the day.

Look for: who starts early and with what (teaser, waitlist, early access); offer depth by week; a creative refresh at the peak versus one creative all season; this season's start versus last season's at the same point.

Output:
- Timeline table: brand | prep start | peak week | ads launched | offers by phase | formats.
- Per brand: the season in 3 lines, with links per phase.
- This season versus last: who is earlier, later, quieter.
- A week-by-week plan for the user: what to launch when, offer per phase, formats, 3 headlines.""",

    "competitor_watch": """\
PLAYBOOK: competitor_watch. What competitors launched, dropped and kept on Google since last time.
How the diff works: get_google_ads remembers each advertiser's last fetch (same domain or advertiser_id, region, topic and limit). A re-fetch 24h+ later returns changes.new_since_last_fetch (creative ids) and changes.dropped_since_last_fetch (a count; dropped ids are not listed, never guess them); changes.launched_last_7d lists ads first shown in the last 7 days, even on a first run. The first run is the baseline: say so and report the last-7-day launches. A run under 24h after the baseline gets no diff (the baseline is kept, so the next run covers both days). Daily runs: on a no-diff day, report launched_last_7d and say the diff comes next run.

Method:
1. Per brand: get_google_ads(domain="<domain>") with the same region and limit as last time.
2. Per brand: new (ids), dropped (count only), still running (the rest; note long-runners that survived). "Dropped" can also mean an ad fell outside the limit: say so when the fetch hit it.
3. get_google_ad_details(ad_url=["<adUrl>", "<adUrl>"]) on the new ads only, for headlines, landing pages and regions.

Look for: a new angle or offer; a burst of launches (refresh, scaling, a promo); a mass drop (strategy shift, season end); new regions or landing pages (new product or market); the same move from several brands at once.

Then offer a scheduled task in the user's assistant, weekly or daily, with a prompt like "Run the competitor_watch playbook for A, B and C with the same settings." This server sends no alerts itself.

Output per brand: launched (count, links), dropped (count), still running (count, longest-runner), what it suggests (inference). Close with 3 lines: what to respond to and what to ignore.""",
}

PLAYBOOKS = {job: f"{body}\n\n{RULES}\n\n{OTHER_PLATFORMS}" for job, body in _BODIES.items()}
