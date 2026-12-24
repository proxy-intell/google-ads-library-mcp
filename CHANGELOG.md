# Changelog

v1.2.1 · Dec 24 · Google

## `npx` install works on a stock Python

### fixed
- **`npx` install works on a stock Python:** the first launch installs the Python packages into its own virtual environment, so Homebrew, Debian and Ubuntu Pythons no longer block it. Set `PYTHON_PATH` to use your own.

v1.2.0 · Nov 30 · Google

## Eight playbooks, and ad details in one call

Playbooks now cover scripts, audits and swipe files, not just teardowns. And a stack of ads no longer means a stack of calls.

### new
- **Five more playbooks:** `script_writing` (YouTube ad scripts), `ad_audit` (one brand against category leaders, for a pitch), `creative_refs` (a swipe file grouped by pattern), `landing_teardown` (the pages behind long-running ads) and `holiday_teardown` (what ran each week of a season). Same prompt menu, same `get_playbook`.
- **Several ads at once:** pass a list of ad URLs to `get_google_ad_details`. A URL that fails keeps its error, so it never reads as an ad with nothing in it.

### fixed
- **Image-only text ads:** some Google text ads carry their copy only as an image. The result now says so and points at `analyze_ad_image`, instead of looking empty.
- **Sharper playbooks:** every finding is marked seen or inferred, a failed lookup gets one retry, and each run ends with a coverage line. `competitor_watch` explains daily runs and same-day re-runs.
- **Plainer tool descriptions:** they say what each tool returns, without telling your AI what it must do.

Upgrade: `git pull`, then restart your MCP client.

Also self-hosted: [Facebook](https://github.com/proxy-intell/facebook-ads-library-mcp), [LinkedIn](https://github.com/proxy-intell/linkedin-ads-library-mcp), [TikTok](https://github.com/proxy-intell/tiktok-ads-library-mcp). Or all four in one connection, no keys, with all twelve playbooks: [Proxy](https://useproxy.dev/me/selfhost-google?utm_source=github&utm_medium=release&utm_campaign=google-ads-library-mcp).

v1.1.0 · Nov 20 · Google

## Look up any brand, and watch YouTube ads

You used to need the advertiser ID before you could see a single ad. Now a brand name is enough, and video ads finally get analysed.

### new
- **Find a brand by name:** `get_google_platform_id` turns "Purina" or "purina.com.mx" into advertiser IDs and domains. Pass a list to look up several at once. It also tidies queries like "Purina Mexico" for you.
- **See what's new since your last pull:** fetch a brand again a day or more later and the result lists its new ads and how many stopped. Ads first shown in the last 7 days show up on the first pull too.
- **Playbooks:** competitor teardown, prospect lists and a weekly competitor watch, in your client's prompt menu or via `get_playbook`.

### fixed
- **Video ads can be analysed:** Google video ads only come with a YouTube link, which the tool couldn't download. Gemini now reads the YouTube URL directly.
- **Video analysis on a current model:** moved off Google's deprecated SDK, and off a retired model. `GEMINI_MODEL` in `.env` switches it.
- **Image analysis your AI can see:** `analyze_ad_image` now returns the image, not base64 text.
- **Fewer flaky lookups:** server errors get one retry, and a failed lookup says it failed instead of returning nothing.

Upgrade: `git pull && ./venv/bin/pip install -r requirements.txt`, then restart your MCP client.

Also self-hosted: [Facebook](https://github.com/proxy-intell/facebook-ads-library-mcp), [LinkedIn](https://github.com/proxy-intell/linkedin-ads-library-mcp), [TikTok](https://github.com/proxy-intell/tiktok-ads-library-mcp). Or all four in one connection, no keys: [Proxy](https://useproxy.dev/me/selfhost-google?utm_source=github&utm_medium=release&utm_campaign=google-ads-library-mcp).
