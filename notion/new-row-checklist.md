# A new row in a database — the checklist

Asked for on 2026-09-28: every time a page is added to one of the site's databases, these are the
extra steps, beyond writing the page itself. Go through the section for that database top to bottom;
each box is something that has gone wrong, or would have, when it was skipped.

**For every new row, whatever the database:**

- [ ] The row is **shared to the web** in Notion, or Super cannot fetch it (a trashed or private page
      is a 404; one that was already live keeps serving from Super's cache until its next refetch).
- [ ] Its **path in Super** (Pages) is the one we want — short and lower-case, like the others.
- [ ] **No spacing blocks**: no dividers, no empty paragraphs — space is CSS (`docs/homepage.md`, "No
      divider makes space anywhere").
- [ ] **Refresh the page in Super**, and the pages that list it (named below) — Super does not pick up
      a Notion edit until it refetches, and its own sync can take hours.
- [ ] **Check it on the live site**: the page builds, it is in `sitemap.xml`, it has no `noindex`, and
      its `og:image`, title and description are the new ones.
- [ ] **Its section names land** (CLAUDE.md, "Every major section has a name"): a guide's `#step-1` … `#done`, a chain
      page's `#terms` … `#common-questions`, a post's `#sec-…` come by pattern — open one on the live page; a new
      main page gets its sections into `anchors.js` `NAMES` and its row in `docs/paths-and-404.md`, "Section names".
      List the new names in the reply.

## SEO — every new page, whatever it is

The user, 2026-09-28: every page added to the site goes through all of these before it is done — they are
the steps of the SEO audit of 2026-09-26/28, for Google and for AI search. Keep this list current.

- [ ] **Its head in Super carries its canonical**, `<link rel="canonical" href="https://encapsulate.xyz/<path>">`
      (the homepage's ends in `/`). A page with a `head/*.html` file: add the line to the file, commit,
      and paste the **whole file** over the page's head. A post, guide or chain page (no file): its head is
      that one line. **Read the page's snippets first — a page holds one head, and writing a new one
      replaces what is there** (on 2026-09-28 that took every main page's CSS; see CLAUDE.md "Head files").
- [ ] **Title** under 60 characters, " - " as the separator where the page carries the site's name: a post's
      own Name (or a shorter `meta:title`), a chain page "<Name> staking - Encapsulate" (`og_cards.py
      chains`), a guide "<Chain> Staking Guide" in Super's SEO settings, a main page "<Page> - Encapsulate".
- [ ] **A description of its own**, 120–160 characters, not shared with any other page: a post's Lede, a
      guide's "Title. Lede" (`og_cards.py guides`), a chain page's facts sentence (`chain_pages.py --facts
      "<Name>"`), a main page's Super SEO description. The pre-audit crawl found 17 guides sharing 5.
- [ ] **Social card**: `scripts/og_cards.py posts|chains|guides --only <path>`, then **refresh the page in
      Super twice** — the first build serves Notion's signed file link, which expires; the second serves
      Super's own copy (`assets.super.so`, or `superso.b-cdn.net` for new files since 2026-11). Check `og:image`'s host.
- [ ] **The facts are in the HTML**, not only drawn by a script — AI crawlers (GPTBot, ClaudeBot,
      PerplexityBot) do not run JavaScript. A chain page: `chain_pages.py --facts "<Name>"` after its
      properties are set (and again whenever they change). A post or guide: its words are Notion blocks.
- [ ] **Links in**: a plain `<a>` reaches it — a post from /blog, a chain page from /networks, a guide from
      /guides and its chain page's green button, and a post about a chain that is live links that chain's
      page in its foot.
- [ ] **Structured data** builds: `script#enc-ld-post|chain|guide` in the head once the page has built
      (post.js, chain.js, guide.js); the homepage's Organization and WebSite are in `head/home.html`.
- [ ] **Not ready, not public**: a draft has no path in Super or is not Live; noindex only in that page's
      own head, **never** in the site-wide head. A guide: noindex while its Status is not Live, and
      `scripts/guide_index.py` says which are out of step (`docs/seo.md`, "A guide is public only when it is Live").
- [ ] **A renamed or moved page** 308s from its old path (a `permRedirect` page in Super), and any typed
      link to the old path in Notion is updated. A removed page with a clear successor redirects to it;
      one without simply goes (404).
- [ ] **Check the live HTML** after the refresh: status 200, one canonical and it is its own, the title, the
      description, `og:image` on Super's own host, no noindex, in `sitemap.xml`.
- [ ] **llms.txt**: `python3 scripts/llms.py`, commit `llms/`, and upload the files that changed to Super → Files
      (remove the old one first; `docs/seo.md`, "llms.txt"). A new page joins the index and its full-text file.
- [ ] **Search Console, every new page** (CLAUDE.md, "After every task, Search Console"; I do it, in the user's signed-in
      Chrome): URL inspection → not on Google → REQUEST INDEXING; past the day's quota, add it to `docs/todo.md`,
      "TODO — Search Console". A moved page: inspect the new path. Say in the reply which were requested.

## Removing a row

- [ ] Back it up first (the row and its blocks, as `backups/<what>-<date>.json`).
- [ ] Search Console: if the removed page is on Google, Removals → New request (or leave it to the 404 or redirect, and say so).
- [ ] Rebuild llms.txt (`python3 scripts/llms.py`) and replace the changed files in Super → Files.
- [ ] Remove its page in Super (`removeSitePage`), then put it in Notion's trash — a refetch of a trashed
      page makes it 404, but Super keeps serving its cached copy until then.
- [ ] A successor exists (a guide for a guide post)? Add a 308 at the old path to it.
- [ ] **A testnet we stopped running** (Pharos's Atlantic, 2026-11-05): the row goes, because /networks says "Every chain
      we keep online". A testnet row has no page in Super, so: back it up, check no guide or post relates to it, archive
      it (Notion's trash, restorable), and write the testnet fallbacks in "the counts typed as fallbacks" below. If the
      chain's mainnet row stays, the distinct-chain words do not move. If it was testnet-only, they do.
- [ ] Refresh every page that listed it — /blog, the homepage, **and every post** (each still carries the
      old "More Blog Posts" gallery in its HTML, hidden on screen but read by crawlers).
- [ ] A post: the /blog cards and the social cards take their tint from the post's place on the index, so
      the posts after it shift — re-run `og_cards.py posts --only …` for those whose `i % 5` changed.

## Blogs — a new post (`a148eb7f…`)

- [ ] **Start from the template** — "New page", the database's default (rebuilt 2026-09-28): the
      contents column (Notion's table of contents) beside the article column, which opens on an empty
      paragraph — nothing else. Status starts as In Progress — set Live when it is ready. ("More Blog
      Posts", its gallery and its button were taken out on 2026-09-28: the post page hides them and
      takes the next post from the /blog index, and its foot links back to /blog.)
- [ ] **Properties:** Name (the title), Published Time, Tags (**one**, the post's category: Networks,
      Trends, Security, Zero knowledge or Operations), Status = **Live** (anything else is left off the index),
      **Lede** (the head's two lines), **Network** — pick the post's row in the Networks set (its mainnet row
      if we run the mainnet, else its testnet row; leave it empty for a chain not in the set or a post about
      no chain): it gives the closing ask, its chain name, the link and, through **Network token**, the ticker —
      **Read** (minutes at 230 words a minute — "Shortest read"; the daily job fills it). **The byline is whoever creates the row** (Person =
      Notion's "Created by"; there is no Author property since 2026-10-01), so the post's author creates it.
- [ ] **Cover (2000 * 408)**, first file = the post's **glyph**: a 600×600 PNG, black mark, the ink 80%
      of the frame (the `blog-glyphs` convention). It is the index card's mark, the post head's mark and
      the social card's glyph. No chain? Leave it empty — the card takes a pastel shape.
- [ ] **The page:** the article in a two-column block with Notion's **table of contents** in the first
      column (post.js finds the post by it); **no** H1 repeating the title and **no** "Written by" block
      (the head is the title, the byline comes from Person, the row's creator); no banner image at the top; section
      headings are Heading 2; a code block's caption starts with its file name in inline code for the
      kicker; a table with column labels has **Header row** on. **Export a diagram at least 1360px wide** — twice the
      680px column; Super serves the original pixels (it does not blur them), so a narrower file is what looks soft
      (2026-09-23).
- [ ] **Social card:** `python3 scripts/og_cards.py posts --only <slug>` (after the post is live — it
      finds the row through the sitemap). Sets `meta:image` and `meta:description` (the Lede). No
      `meta:title`: the post's own title is the page title.
- [ ] **Refresh:** the post, /blog and the homepage (its rail shows the newest three).
- [ ] **Check:** its card on /blog (category, date, glyph), the post's head, rail and "next post", and
      the Learn panel in the navbar (it reads the first four cards).

## Networks set — a new chain we validate (`3dde800a…33b7f1…`) — the whole run

Done end to end for **Cosmos Hub on 2026-10-05** (mainnet and testnet, after Axelar) and **Pharos on 2026-11-05**
(a testnet row that reached mainnet); the user asked for it to be written down as a repeatable process, and on
2026-11-05 to follow it for every new network. Go top to bottom; nothing here follows from anything else by itself
unless it says so. Ask the user only what is theirs: the chain's place in the order, whether its testnet goes in too,
and which logo if the chain has more than one. **The place has a default: the Order runs by tier, alphabetical inside
a tier**, so take that and say so in the reply rather than stopping to ask ("after Axelar" was the user's own choice).

**First read the set: is the chain already a testnet row?** Testnet-only chains are in it (Pharos was one). Then this is
an upgrade, and three things change: its glyph is the row's own Cover (step 1 needs only a fresh upload for the new
row); the testnet row is **edited, not added**, to the new Order and Tier, and Status "Not launched yet" → "Live on
both", Role left as it is; and **only the mainnet count moves** (step 5): the testnet count and the distinct-chain words
("Thirty-six teams") already count it. A write of "Thirty-seven" would be false. **Ask whether we still run that
testnet**: the row can outlive the work, and ours on Pharos had (see "Removing a row"). Our pool in the testnet's set is
proof we run it; its absence is a question for the user, not an answer.

**Confirm from the chain that we are in, before anything else:** our validator in the live set, and since when. "We got
onboarded" arrives before the docs do. Our own repos say what is deployed: the chain's `-ansible` inventory,
`monitor-ansible`'s alerts, and any dashboard of ours (Pharos's hub read the set for us).

**1. The glyph** — the chain's own current mark, never a re-drawing.
- [ ] Already a testnet row: download its Cover, look at it, and upload that file again for the mainnet row. Otherwise
      find the official vector: the chain's site (its structured data names the logo file — cosmos.network's
      `"logo": …/images/cosmos-logo.svg`), its brand kit, then `cosmos/chain-registry` `<chain>/images`. A
      wordmark carrying the mark can be cut: take the mark's `<path>` alone into its own SVG (the Cosmos Ø is
      path 5 of the wordmark). The site icon (`/icon.png`) shows what the mark is meant to look like.
- [ ] `scripts/make_glyph.py <mark.svg> <out.png> --mode alpha` (see `scripts/GLYPH-SPEC.md`). It needs
      pillow, numpy and cairosvg, which no Python here has: `python3 -m venv <scratchpad>/glyphenv &&
      <scratchpad>/glyphenv/bin/pip install pillow numpy cairosvg`, then run it with that python. Pass: 600×600,
      opaque share 5–13%. Look at it on a pastel disc on paper and on ink before uploading.

**2. The facts, read from the chain** — and written down in `notion/networks-set-values.md` (Per chain).
- [ ] Rate: the site-data reader, `node -e` on `sources/cosmos.mjs` `apr({rate:{source:"measured",slug}})`
      (staking-explorer.com; check the slug answers — `cosmoshub`, not `cosmos`), cross-checked with
      `calculated_apr` and the wallet's own figure. **The row's rate is after our commission**: APR × (1 − rate),
      one decimal.
- [ ] Another family: work the rate from the contract and **check it against a real payout on our pool**, the reward
      event and the delegator's balance, which also proves the commission split (Pharos, 2026-11-05: 29.58% by the
      formula and by the first payout; 729.33 + 81.05 of 810.38). **Use the stake of the epoch running, not the last
      payout**: right after a batch joins, the last payout overstates the rate by a fifth. A number in our own notes can
      be out of date: the hub's code still said Pharos's rewards were off, and the chain said they had been on for a week.
- [ ] Commission (rate, max, max change), unbonding, slashing params, minimum self-delegation, delegators.
- [ ] **Since** = the validator's signing-info `start_height` → that block's time (the commission's
      `update_time` is the creation time too). Block time = blocks since then over the seconds since then. An EVM chain:
      bisect the contract's active set with a historical `eth_call` (the public node keeps it), then read the event at
      that block: Pharos's answer was the round-looking 22,169,000, and it was truly the epoch's first block. A date
      this month draws no "N months" on the page, which is fine.
- [ ] Any older validator of ours on the chain (KingSuper on the Hub): its state, and that it is not the one shown.

**3. The rows**
- [ ] Back up the whole set (`backups/networks-set-before-<chain>-<date>.json`).
- [ ] **Make room in the Order**: every row (mainnet and testnet) at or after the new place moves down one —
      a chain's mainnet and testnet rows share one Order, and every view sorts by it.
- [ ] **Mainnet row**: Name, Stage Mainnet, Order, **Tier** (god, high, medium, low, filth — its row in the
      /networks close, its tile on /services; the L1 openings page rated it — ask the validator-research session for its tier),
      Cover (the glyph, `notion.upload`, one upload per row), Token, Address, Reward rate + Rate updated,
      Commission, Compounding, Unbonding, Unbonding days, Chain slashes, Slashing events, Explorer, Since.
      Leave Status and Role empty (mainnet rows carry neither).
- [ ] **Testnet row** if we run its testnet: Name, Stage Testnet, the same Order and Tier, Cover, Status
      ("Live on both" — or "Not launched yet" for a testnet-only chain), Role ("Operating its testnet"). Already there:
      edit it (the box above). **A free Order number needs no moving**: 16 was empty after Lido and SSV.network became
      one, and Pharos took it, so no other row was touched.

- [ ] **A post about the chain:** a post's Network points at the mainnet row once we run the mainnet, and the row that
      was its testnet leaves it with no ticker and no link to stake. Search Blogs for the testnet row's id and the chain's
      name, move the relation, refresh the post (`/blog/pharos`, 2026-11-05).

**4. The chain page** (mainnet rows only) — create the guide first (step 8): its address goes in `guide_url`.
- [ ] `notion/chain-pages.json`: a record after its neighbour, in the others' shape — the line, the green
      button, the four "what we run" rows, the five questions from step 2's facts, `research` with "since how",
      "cadence", the rate, sources and notes, and `other` (our validator on the explorer). Keep the file's own format
      (`json.dumps(d, indent=1, ensure_ascii=False)` + a newline) or the diff is the whole file.
- [ ] **Do not copy a sibling's words: every record's stock line is a claim about this chain, so check each one.** Against
      the chain's `-ansible` inventory and its alerts: "Bare metal, two regions, with a hot standby" and "A standby node
      takes over"; "A missed block wakes someone up" (the alert exists, and is critical). **An inventory can miss a
      standby:** Pharos's lists one host and the chain has one, as the user confirmed the same day, so a stock line the
      repo cannot show goes to the user as a question in the reply, not out of the page. **After any `chain_pages.py`
      write, read the sentence back from the served HTML**: a run that timed out on 2026-11-05 printed its traceback
      into a chained command that still exited 0, and the page kept its old answer. Against the explorer: "Our signing and votes are on the explorer" (Pharosscan shows no validators, so
      the line became "Our stake and rewards are on-chain"). Against the contract: "They stay in your wallet" (delegated
      PROS sits in the staking contract). Say in the reply which stock lines changed and why. **The Explorer property**
      is the floating dock's Our validator link, and the button's own is `other.url`: two fields, so write both, the same
      address (Pharos's dock kept Pharosscan after the button moved, 2026-11-06). Where no explorer has validator pages,
      the pool owner's address, noted in `research`. Chain slashes follows the docs (none
      automated and governance only: unticked, as Monad) and the offline answer carries the nuance.
- [ ] **The green button** is our guide for that chain once the guide is Live; until then the wallet's own
      staking page with our validator — for a Keplr chain
      `https://wallet.keplr.app/chains/<keplr slug>?modal=staking&chain=<chain id>&validator_address=<valoper>&step_id=2`.
      Load it in headless Chrome (`scripts/livecheck.mjs`) and check it lands on the chain. Our own dashboard counts
      (Pharos: `stake.pharos.encapsulate.xyz/stake/<pool id>`). Keep `guide_url` and `until` beside it.
- [ ] **List every staking route before writing that a chain has none, and open each in a browser.** Search for them, and
      read the links on what you find: "Pharos publishes no staking page" was written on 2026-11-05 from three guessed
      addresses, and its page was at port.pharos.xyz/stake, found through a link on Stakely's blog. For each route, the one
      question is whether a reader can delegate to us there. Press the Stake buttons on the validator pages you find:
      ExploreMe's opens its own staking page with our validator already chosen.
- [ ] **The Our validator link: look past the chain registry before settling for an address page.** The registry names the
      chain's main explorer alone, and other validators run explorers that are in no registry: on Pharos the user found
      ExploreMe's validator page after I had said no explorer had one (2026-11-06). Search the chain's name with
      "validators", and our pool id or valoper. Say "I found none", never "there is none".
- [ ] `python3 scripts/chain_pages.py --dry "<Name>"`, then without `--dry`, then `--facts "<Name>"` (the facts
      paragraph and `meta:description`).
- [ ] **Super** (the MCP, since 2026-10-27): `create_page` (`path: "networks/<slug>"`, `notionPageUrl`: the row), then
      `get_code` to see its head is empty, and `set_code` with its one canonical line. (The dashboard's GraphQL is the
      fallback: `createSitePage`, `createSiteSnippets`. On a page that has a head, read it first and write the whole thing.)

**5. The counts typed as fallbacks** — the live counts come from the set (`encCounts`, read from /services), but
these are what shows before that read lands, and what a crawler reads. Find them by scanning the served HTML of /,
/networks and /services for the numbers (the block id is the last `id="block-…"` before the figure); on 2026-11-05 they
are (block ids):
- [ ] homepage stat `5a0aab75-5b8e-46fa-a72c-1be176e0eb9f` ("29"), Why Stake database (`bd1e4d48…`), the "No slashing"
      row (`464530ed…`, found by a search for its title)'s **Caption right** ("29 secured");
- [ ] /networks eyebrow `3e6e800a5138814d87b0d0358084ef7b` ("29 mainnets · 20 testnets"), the mainnet count
      `3dce800a5138818e8123ed8b8471935d` ("29"), the testnet count `3dce800a5138812a995cd075afdf49a2` ("20"), the close's
      heading `3e7e800a…fd75c9b60` ("Thirty-six teams chose us." — the number of distinct chains, mainnet or testnet);
- [ ] /services ask `3e4e800a…2f95f47fb4` ("Thirty-six chain teams…"). The other numbers the scan finds on /services
      (21, 28, 29, 36) are the set's Orders in its hidden gallery, not counts;
- [ ] `navbar.js` CONTENT["/networks"] ("29 mainnets, 20 testnets") and FOOT ("See all 29", twice) → build, release,
      paste the site head (by hash), refresh every page. CLAUDE.md's "the 29 chain pages" with them.
- Back up each block first (`backups/<chain>-counts-<date>.json`); they are single plain runs — write plain text. Assert
  the old text before each write, so a block that has moved stops the run.

**6. What follows by itself — check it, do not assume it** (`encCounts()` returns a **promise**: await it)
- [ ] `await encCounts()` on /networks: mainnet, testnet and chains counts, and the chain in `list` at its Order
      with glyph, href and tier.
- [ ] /networks: its row in the index after its neighbour; **the lens** — save `.enc-lens-fill`'s background
      (a canvas PNG) and look for the glyph after its neighbour; the close's drifting rows (`a.enc-set-name`).
- [ ] **Homepage network section**: `.enc-net__disc` images in order (the chain after its neighbour), the stat,
      "N secured".
- [ ] The navbar's Networks panel and search, the /services ask tiles, other chain pages' pills. The panel opens only
      on a real hover (`--steps`, `move()` on the button's position from a screenshot); then read the whole document's
      `textContent`, because `innerText` misses it.
- `livecheck.mjs <url> v999 <check.js>` checks the page as served (a tag nothing pins swaps nothing). A check or a
  steps file's `at()` is a function body, so it needs `return`.
- Two lists are fixed designs and do **not** follow: footer.js ROTATE (ten chains) and covers.js's /networks cover
  field (24 placed marks). Leave them unless the user asks.

**7. The jobs (site-data, the GitHub Actions)**
- [ ] `config/chains.json` (a Cosmos chain: set, record — the Governance Record's Network option, created on
      the first vote — registry, prefix, valopers, explorer, proposal, since, rate) and `config/stake.json`
      (family, registry, address, decimals, coingecko, reference). Another family needs its reader in `sources/`
      first; a new EVM contract is a new `kind` in `sources/evm.mjs`, in both `READERS` and `RATES` (Pharos: PR #216,
      with `config/chains.json` `rates.chains`). A rate reader must fail rather than guess: Pharos's refuses if the
      supply stopped growing. **Keep the files' own formatting** (2-space JSON) or the diff is the whole file.
- [ ] Dry-run with the chain in: `NOTION_TOKEN="$(cat ~/.notion-covers-token)" DRY=1 node jobs/networks/values.mjs`,
      `jobs/governance/votes.mjs`, `STAKE_NO_WALK=1 … jobs/homepage/stake.mjs`; read the chain's lines in `out/*.md`
      (values unchanged, the stake read).
- [ ] Pull request, merge it at once (`gh pr merge N --admin --merge`).

**8. Its guide** (the user, 2026-10-05: a new chain gets a guide page too)
- [ ] Create it **from the template through the API** — Notion-Version `2025-09-03`, `POST /v1/pages` with
      `parent: {type: "data_source_id", data_source_id: "1f6e800a-5138-8164-8d5d-000b068d57da"}` and
      `template: {type: "template_id", template_id: "1f6e800a-5138-8128-ad09-dc4efb52033d"}` ("Stake TICKER with
      WALLET"), properties Name ("Delegate ATOM with Keplr", "Stake PROS with MetaMask" — the verb its wallet's siblings
      use), Networks set → the mainnet row, Wallet Set (MetaMask is `3dde800a-5138-819c-9b0f-ecbb20d35645`), Network
      Mainnet, **Status Soon** (a select). The template's column and step database arrive a few minutes after the page.
      Add it to `docs/todo.md`, "the nine Soon guides".
- [ ] **The team may make a new row for the captures rather than fill this one** (Cosmos Hub, 2026-10-28): convert the
      row that holds the captures, give it this one's Name, and archive the empty one.
- [ ] It stays Soon with no path in Super until the team adds the captures; then follow "Guides Database — a new
      guide" below (the words, Live, /guides/<slug> with its canonical, the card, refresh /guides) and **switch
      the chain page's green button to the guide** (`chain-pages.json` wallet → the guide's Notion URL — its `guide_url` where the
      wallet's staking page stood in for it — and drop `guide_url` and `until`,
      `chain_pages.py --buttons "<Name>"`).

**9. The social card** — after the chain page builds live:
- [ ] `python3 scripts/og_cards.py chains --only <slug>` (sets `meta:image` and `meta:title` "<Name> staking -
      Encapsulate"), then refresh the page **twice** and check `og:image` is Super's own copy and answers 200: on
      `assets.super.so`, or `superso.b-cdn.net`, where new files land since at least 2026-11-05 (the same file does not
      exist on the other host, so do not rewrite the URL). What is wrong is a signed Notion link. Look at the card: it
      is the first proof that the page built.

**10. The L1 openings page** (the networks we do not validate yet) — **not done from here**
- [ ] The page and its research are in `~/IdeaProjects/validator-research` since 2026-10-08. Put a row in the reply's
      Action table: "In the validator-research session: the chain is ours — take it off the L1 page". That session
      asks the user first (Cosmos Hub stayed on it, as pick 01, at the user's word on 2026-10-05).

**11. Refresh and check live**
- [ ] Refresh the chain page, /networks, /services, /guides and the homepage (`sync_page`) — and every page after a
      site-head paste (the dashboard's in-page loop, 3 at a time, a 30 s abort; retry the ones that time out with 90 s).
- [ ] Every sitemap URL serves the new site head; the chain page is in the sitemap, 200, its own canonical,
      title, description, `og:image` on Super's own host, robots "index, follow", the facts paragraph in the HTML,
      `script#enc-ld-chain`.
- [ ] Search Console → URL inspection → REQUEST INDEXING for the new page (mine, not optional — see "SEO — every new page").
- [ ] Update `notion/networks-set-values.md` (Per chain) and `docs/networks.md`. Whatever this run met that these steps
      did not say, write it in here before closing the task.

## Guides Database — a new guide (`1f6e800a…8181…`)

- [ ] **Start from the template** "Stake TICKER with WALLET" (rebuilt 2026-09-28 after the Axelar guide; it was named
      "NETWORK_NAME"): the step
      database with Axelar's properties and one sample step ("01 · Step title") — nothing else.
      Network starts as Mainnet and Status as Soon — set Live when it is ready. Name the page and its Title
      the same way, "Stake SUI with Slush" (the ticker and the wallet), and
      replace the sample step with the real ones. ("View More Guides", its gallery and its button were
      taken out on 2026-09-28: a guide page hides them and takes the next guide from the /guides index,
      and its close band carries "All guides". It was taken out of every other guide the same day.)
- [ ] **Properties:** **Name** — the guide's title, "Stake AXL with Keplr" (the head, the navbar, the picker, the card;
      there is no Title property since 2026-10-01), **Lede** (the head's
      line; also the description), **Networks set** relation (the mainnet row — the chain's mark; its
      path in Super is /guides/<chain>, or /guides/<chain>-<wallet> for every guide of a chain with more than one,
      the old /guides/<chain> a 308 to the first — Starknet, 2026-10-23, Vara, 2026-12-07, Pharos, 2026-12-08; each its own `meta:title`, "<Chain> staking
      guide with <wallet> - Encapsulate"), **Wallet Set** relation (the wallet must be a
      Wallet Set row with its glyph in Files & media), Step, Time, Network (Mainnet / Testnet; Rough
      keeps it off the picker), Status. (Cover went on 2026-09-28 with the "View More Guides" sections it
      pictured; Ticker is read by nothing.)
- [ ] **The steps:** the guide's own slide database, one row per step — Name ("01 · Unlock Keplr"),
      Step, Body, Watch, Surface, Link, and the capture as the row's Cover. **Every step has a Surface and its Link** — the page its capture
      shows (the capture's file name is that address) or, for a wallet-extension step, the wallet's site (keplr.app,
      slush.app, metamask.io); the surface label is drawn as the link. **Its gallery must show Body,
      Link, Step, Surface and Watch, in that order** (Axelar's); the template's gallery carries that
      once it is set there, so a guide made from it inherits it — without them the page stays raw.
- [ ] **A chain page that pointed outside the site** (Lido DVT; Vara and Chain4Energy were the others) now points at the
      guide: set the chain's `wallet` in `notion/chain-pages.json` and run
      `python3 scripts/chain_pages.py --buttons "<Name>"`.
- [ ] **Social card:** `python3 scripts/og_cards.py guides --only <slug>`. Sets `meta:image` and
      `meta:description` (the Lede). Give it the title the other 33 carry, "<Chain> Staking Guide", the
      way they carry it: as the title in Super's SEO settings for that page (the Guides database has no
      `meta:title`).
- [ ] **Refresh:** the guide, /guides.
- [ ] **Check:** the picker offers it (chain and wallet), its head (disc, wallet mark, title, lede, "N
      screens"), a step band, the close's "next guide", the navbar's Learn panel.

## Converting a guide — the run (the team adds the captures, I write the words)

Done this way for Axelar, Sui (Slush and Nightly), Espresso, Monad, Terra, Agoric, NEAR (Meteor and Intear), Lumera, Passage, Gravity Bridge, ixo, Sommelier, IOTA, Mina, Starknet (Ready X, Braavos and Bramble), Zilliqa, Cosmos Hub, Pharos (MetaMask and Anvita Mate), Supra, Ika, Vara (SubWallet and Polkadot.js), Chain4Energy and Avail; the
user asked for it written down on 2026-10-08. A guide is converted once its step database holds one capture per
step; the team names the steps, the words are mine.

- [ ] **Fetch it**: `python3 scripts/guide_steps.py "<part of the guide's Name>"` — prints the row (Step, Time, Lede,
      description) and every step (Name, Surface, Link, Body, the capture's file name), downloads the captures and
      writes the backup `backups/<guide>-guide-<date>.json`.
- [ ] **The chain's facts**: `notion/chain-pages.json` (its five answers: rewards cadence — every block, or once a day
      on ixo — unbonding, downtime) and the Networks set row (Commission, Address, Token). A capture that shows a
      different commission is a finding to report, not a number to copy.
- [ ] **Look at every capture**, then write each step (into Notion with `python3 scripts/write_guide.py SPEC.json`, its
      spec's form in the script's head; `--dry` first):
      **Name** "01 · <the action>" (short: Press Start Staking, Find Encapsulate, Check our numbers, Enter an amount,
      Unlock Keplr, Approve in Keplr, Check the dashboard);
      **Surface** "On <host>" or "In the <wallet> extension";
      **Link** — every step has one: a website step the address its capture was taken at (the file name is that
      address: `wallet.keplr.app_chains_terra_tab=staking&modal=…` → `https://wallet.keplr.app/chains/terra?tab=staking&modal=…`;
      `ping.pub_ixo` → `https://ping.pub/ixo`), an extension step the wallet's site (keplr.app, slush.app, metamask.io);
      **Body** — what the screen is, then the one action the ring is on; **as short as the same step in its sibling
      guides** (Lumera's step 1 grew a clause about a Keplr prompt and the user cut it, 2026-10-06);
      **Watch** — the one check that prevents a loss on that screen (the address bar, the validator's address, the
      amount and its unit, the message to approve, the unbonding wait) or nothing. Never a sentence the capture does
      not show. **An address the reader pastes is inline code** (⌘E, or `annotations.code` through the API) in Body
      or Watch: the page makes it a press-to-copy — the address in mono with a copy mark, the house tooltip "Copy",
      then "Copied" (2026-10-14; the two words are the copy toggle's `copy` and `copied` lines). Only the full address,
      written whole — the page wraps it inside its box — never a short form the wallet shows (`0xedd6…c9ab`) and
      never a site's address. Through the API, send the run as `{text: {content}, annotations: {code: true}}` and the
      rest of the text plain, without the annotations read back (see "Editing Notion" in CLAUDE.md).
- [ ] **Copy the model for its flow**, changing only the chain, the token, the address and the facts:

      | Flow | Steps | Model guides |
      |---|---|---|
      | Keplr Dashboard + the Keplr extension | 7 | Terra, Agoric, Lumera, Passage, Sommelier, Cosmos Hub |
      | ping.pub + the Keplr extension | 7 | Gravity Bridge, ixo — check the amount's unit (Gravity's form showed ugraviton, a millionth of a GRAV) |
      | Meteor's web wallet | 8 | NEAR — "Stake Now & Start Earning" stakes with Dew Finance; the form opens on Meteor Pool |
      | MonadVision + MetaMask | 11 | Monad |
      | Espresso's dashboard + MetaMask | 9 | Espresso |
      | SuiVision + Slush | 10 | Sui |
      | the IOTA Wallet extension + the IOTA explorer | 7 | IOTA — its popup is 360 × 600, so its captures are 720 × 1200 and its guide has a 360:600 frame of its own (guide.css, `#page-guides-iota`) |
      | Voyager's staking dashboard + the Ready X extension | 9 | Starknet — the Reward address is filled with the connected wallet; our staker address finds only us in the search |
      | Voyager's staking dashboard + the Braavos extension | 9 | Starknet's second guide — the side panel's own Approve, Sign and Transaction completed screens |
      | Faroo's Native Stake page + MetaMask | 11 | Pharos — Faroo also offers Liquid Stake (stPROS, spread across validators); the guide stays on Native Stake. Our pool ID finds only us in its search; a stake activates at the next epoch |
      | Zilliqa's staking portal + the Bearby extension | 8 | Zilliqa — our pool is on the Liquid tab (encapZIL); Bearby labels our delegation contract Unknown |
      | the Auro Wallet extension | 9 | Mina — its popup is 375 × 596, captures 750 × 1192, a 375:596 frame of its own (`#page-guides-mina`); no amount, Mina delegates the whole balance |
      | the StarKey extension | 11 | Supra — its popup is 360 × 600, captures 720 × 1200, IOTA's 360:600 frame (`#page-guides-supra`); StarKey's review screen does not name the pool, so the form is where to check it |
      | Inkwell Finance's Stake page + Slush | 9 | Ika — the Self-Managed tab; Inkwell calls Ika's own `request_add_stake`, the stake stays in the wallet. Slush's popup came in at 720 × 1200, the 360:600 frame (`#page-guides-ika`); a new stake shows as Activating until the next epoch |
      | the SubWallet extension | 17 | Vara — SubWallet ticks two validators of its own: the guide unticks both before finding Encapsulate (its search matches our address too). Captures 720 × 1576, the house frame. When the team's Step numbers clash, the capture file names' "(N)" give SubWallet's order |
      | C4E's staking dashboard (wallet.c4e.io/staking) + the Keplr extension | 10 | Chain4Energy — the dashboard's terms box comes before any wallet connects; its search by name finds only us. All captures in the house frames |
      | Avail's staking dashboard (staking.avail.tools, the same build as staking.availproject.org) + the SubWallet extension | 19 | Avail — nominate through Favorites: heart Encapsulate, then From Favorites (the other methods pick validators for you); the search takes our address. SubWallet's popup came in at 760 × 1200, a 380:600 frame of its own (`#page-guides-avail`) |
      | Vara's staking dashboard (staking.vara.network) + the Polkadot.js extension | 17 | Vara's second guide — Avail's dashboard and Avail's words: Browse Validators, heart Encapsulate, From Favorites. Polkadot JS sits under Developer Tools in the Connect window; the extension has no unlock step, it asks the password to sign. A new wallet in the Wallet Set needs its glyph (`make_glyph.py`) |
      | the Anvita Mate app + its page in the browser + MetaMask | 17 | Pharos's second guide — Pharos Port's native staking. The app hands signing to a page it serves on 127.0.0.1, which MetaMask names and marks HTTP; no search, so the Watch gives our owner address; compounding is the staking contract's operator grant (steps 12–15), and it leaves a small stake's rewards unclaimed (step 17). A guide's "wallet" must differ from the chain's other guide's, or the picker shows two of one name |
      | the Bramble extension | 10 | Starknet's third guide — staking is in the wallet (STRK → See more about STRK → Stake → All validators); Confirm signs, there is no other window. The list has our staker address short, so step 5's Watch gives it in full. Bramble makes the account its own reward address |
      | the Nightly extension | 8 | Sui's second guide — Stake on the home screen opens Regular staking on a validator Nightly picks: Change Validator, search "enca", Encapsulate. Create position sends the stake with no confirm screen, so step 5's Watch is the last check; its Fee line is the real fee |
      | Intear's web wallet | 7 | NEAR's second guide — Stake on the home screen opens Stake with a Validator, liquid staking (Meta Pool, RHEA) above Native Staking: the search finds "encap", Stake on our row. Stake sends with no confirm screen (Intear's code queues it at once) and no fee line; MAX keeps 0.01 NEAR back |

- [ ] **The guide's wallet follows the captures**: its Name ("Stake <TOKEN> with <wallet>"), its Wallet Set and the
      chain page's green button (`notion/chain-pages.json` → `chain_pages.py --buttons "<Name>"`) must name the wallet
      the captures show — Sommelier's row had come from the template as MetaMask, for a Keplr guide (2026-10-09).
- [ ] **The guide row** follows the steps, not the other way round (Passage's row said nine for seven captures,
      Gravity's and ixo's six): **Step** = the number of steps; **Time** = half a minute a step, a half going to the
      even (7 → 4, 9 → 4, 8 → 4, 13 → 6); **Lede** "<N> steps across <the surfaces, plainly>, one per screen, each
      with the screen you should be looking at."; **meta:description** "<Name>. <Lede>".
- [ ] **A wallet capture that is not 720 × 1576** (`sips -g pixelWidth -g pixelHeight` on the downloads; a dashboard one
      must be 2800 × 1576) is cropped at the sides by the 360:788 frame. The file name says which device took it —
      IOTA's ended "(Slush unlock)", a 360 × 600 device, not `Extension`. Either the team retakes it with the
      `Extension` device (`notion/guide-screenshots.md`),
      or that guide gets a frame of the capture's shape in guide.css, scoped to its page (`#page-guides-<slug>`) — the user
      wants it per guide, not for all (IOTA, 2026-10-13).
- [ ] **Anything over the screen** in a capture — a cookie banner, a toast — is a retake if it covers the ring or the
      step's control, otherwise an optional retake to report (IOTA's explorer step, 2026-10-13).
- [ ] **A guide that was Soon** goes **Live** once its steps are in: the /guides view lists only Live, and the picker's
      counter ("28 chains · 13 guides" on 2026-10-14) counts the live guides by itself — nothing typed to change.
- [ ] **Take its noindex off** (since 2026-10-28 a guide that is not Live is noindex): `python3 scripts/guide_index.py`
      prints it with the head to write — the canonical line alone, through MCP `set_code`, then `sync_page`. **Cancel
      its removal** in Search Console (Removals → ⋮ → Cancel request) if it has one, before requesting indexing; a
      removal hides it for six months whatever the head says (`docs/seo.md`, "A guide is public only when it is
      Live").
- [ ] **Read it back**: every step has a Surface and a Link (`guide_steps.py` again shows them).
- [ ] **Refresh** the guide and /guides in Super. If the Lede or Step changed, the card shows it: run the content job
      (`gh workflow run content.yml -R encapsulate-xyz/site-data`, its state PR merges itself), check the card, then
      refresh the guide twice.
- [ ] **Check live** in headless Chrome: the guide builds, the steps in order, every surface label a link —
      `W=1440 H=900 node --experimental-websocket scripts/livecheck.mjs https://encapsulate.xyz/guides/<slug> v0
      scripts/guide_check.js` must print `linked` equal to the step count and `missing: []`; then the description and
      `og:image` (on Super's own host) are the new ones. Then **press everything**, at `W=1440 H=900` and at `W=390 H=844`:
      `node --experimental-websocket scripts/livecheck.mjs https://encapsulate.xyz/guides/<slug> v0 --steps
      scripts/guide_press.mjs` presses every Watch out (it must open on the first press, its text inside its box, clear
      of the capture) and every address (it must copy exactly that address), and must end "ok". A Watch out that a
      capture row took the press of (IOTA 5, Near 6 and 8, Monad 7 and 9 until v355) passed every other check.
- [ ] **Record it**: add it to "Converted guides so far" in `docs/guides.md` with what was particular to it, and report a
      table (Step | Surface | What it says | Watch out) plus anything in the captures the team may want to retake.

## The other databases

- **Governance Record** (`c458e5dd…`): rows come from `scripts/gov_*.py` — run
  `gov_rationales.py` after adding any, and check a new chain has a glyph (the set's, or covers.js's
  list). Vote rows get no social card.
- **Portfolio** (/investments, `807c8bde…`): Name, Description, Category, Since, Validator (one of its
  two options), the logo in Files & media. Refresh /investments.
- **Wallet Set** (`3dde800a…8097…`): Name and the wallet's glyph in Files & media — a guide's badge and
  the picker read it. **Make the glyph with `scripts/make_glyph.py`** from the wallet's own logo, an SVG if at
  all possible (a wallet's npm package or wallet-standard registration often carries it as a data URI —
  Slush's came from `@mysten/slush-wallet`), following `scripts/GLYPH-SPEC.md`: pure black on transparency,
  600×600, longest solid side 288, centred, opaque share 5–13%. Check it beside the others on paper and ink.
- **Team** (homepage "Who we are"): Photo (first file = the portrait), roles as pills — **a role pill's
  colour is the portrait's tint**, set it in Notion (the API cannot). **A role is a designation** — a post someone holds
  ("Content & Socials Manager", "Technical Writer"), not a remit ("Content & Community") — **and one per person**: the
  byline prints it, and two pills would run together (the user, 2026-09-21).
- **/services tables** (Dashboards, Playbooks, Bot events, Monitoring builds): fill **Order** — Super
  serves rows newest first and the page sorts by it — and a Dashboard needs its Capture and Menu.
- **Colour** (/brand): Name, the value, Set; a ground also its Job line.
