# The guides

Part of the notes for website-css, moved out of `CLAUDE.md` on 2026-10-08 as they were. `CLAUDE.md` holds
what every task needs and the index of these files.

## The guide page (2026-09-22, design *Staking Guide Variation 1d*)

One step per screen. An ink head with the chain's disc and the wallet's mark, the Title and the
Lede; a paper band per step carrying the number, the surface as a link, the title, the body, the
"Watch out" note and the capture, with the step's numeral hollow at the bottom right and its green
fill rising with the reader's progress; an ink close with the next guide. A link can open a step: /guides/<guide>#step-4, the
close #done (anchors.js, 2026-10-23 — `docs/paths-and-404.md`, "Section names").

**Every word is Notion's**, in three places:

| What | Where |
|---|---|
| A step: its capture and its words | **one row of the guide's own slide database** — `Name` ("01 · Unlock Keplr"), `Step`, `Body`, `Watch`, `Surface`, `Link`, and the capture as the row's `Cover`. Everything about a step is one record (asked for 2026-09-22; the copy was briefly in toggles on the page and that is gone) |
| The head's title and Lede | the `Guides Database` row's **Name** (its page title) and **Lede** — Super does not render a row's properties on its own page, so they are read off /guides, as post.js reads the blog index. **Since 2026-10-01 (v346) the title is the Name**: a Title property ("Stake AVAX with Core") had stood beside a Name that drifted ("AVALANCHE", "Delegate ESP with Metamask"), and the /guides picker's answer card, which read the Name, showed the drifted one. Every Title was copied into its Name and Title deleted (`backups/guides-name-title-2026-10-01.json`); guide.js, navbar.js, og_cards.py and the SEO job read Name. Proved on the live site before and after each step (`scratchpad/guidename/`): all 32 guide pages, the picker's card for every chain and the navbar's Learn rows identical but the picker's card, now the guide's title. The 7 guides with no Networks set row (Stargaze, UX, Quicksilver, OmniFlix, Mellow, Namada, Juno) are **Status Concluded** (to be removed — the user; **hidden in Super on 2026-10-30**, 404, `docs/seo.md`); the /guides view lists only Live, so Mellow left it and the picker's counter reads "24 chains · 24 guides" **Mina was missed** (its page was in the trash then, so it kept Name "MINA"; its Title had been "Stake MINA with Auro"): the user put the page back on 2026-10-18 with its old slides, still unconverted, and asked for its properties to match the others — Name "Stake MINA with Auro Wallet" (every guide is "<verb> <TICKER> with <its Wallet Set row's name>"), Status Live → Soon like the other unconverted guides, so the picker no longer offers it; the card and description made again (`og_cards.py guides --only mina`). Its old "View More Guides" heading, linked gallery and button stay on the page (the user: leave it). Old values `backups/mina-guide-2026-10-18.json` |
| The crumb, "Watch out", "{N} screens", the close band, the Discord line | the **"Guide page copy" toggle on /guides**, `key · value` lines — one place for 33 guides. `{n}` is the step count, `{N}` the same spelled ("Eight screens"), `{next}` and `{chain}` the next guide |

**Converted guides so far: Axelar, Sui twice (Slush, ten steps on SuiVision, and Nightly), Espresso, Monad (below), Terra, Agoric, NEAR twice (Meteor and Intear), Lumera,
Passage, Gravity Bridge, ixo, Sommelier, IOTA, Mina, Starknet three times (Ready X, Braavos and Bramble), Zilliqa, Cosmos Hub, Pharos (MetaMask and Anvita Mate), Supra, Ika, Vara (SubWallet and Polkadot.js), Chain4Energy and Avail** (2026-10-22: Starknet, nine steps on Voyager's
Staking Dashboard (voyager.online) with the **Ready X** extension — Ready's browser wallet, once Argent X; "Ready X" is
its name in the Chrome Web Store and in Voyager's wallet list, so the guide is "Stake STRK with Ready X" (the team had
named it "Ready") and the Wallet Set has a Ready X row since that day, its glyph made with `make_glyph.py` from the
mark on ready.co (alpha, 10.2%). The row came from the template as Braavos: Wallet Set Braavos, a Lede and description
on "the Braavos extension and its dashboard", Step 9 for eight captures, and the chain page's button "Delegate with
Braavos" (`chain_pages.py --buttons Starknet`, now Ready X). Step 4's Watch gives our staker address as a press-to-copy:
Voyager's search finds only us by it, and only us by "encap" (checked on the live dashboard). Step 5's Watch is the
Reward address, which Voyager fills with the connected wallet; step 8 reads Rewards to Claim — every epoch, about an
hour, Claim or Restake — and the 7-day withdrawal (`chain-pages.json`). The first set was eight captures: after the
unlock the team's wallet was already connected to voyager.online, so a first-time reader's connection request had no
step; the team added it the same day as step 4, Ready X's "Connect to Voyager" (the site, the account, what the site
may do), and the row went to Step 9, Time 4, "Nine steps…". The captures are the house sizes (720 × 1576, 2800 × 1576). Old values `backups/stake-strk-with-ready-guide-2026-10-22.json`

**Cosmos Hub (2026-10-28): "Delegate ATOM with Keplr", seven steps on the Keplr Dashboard with the Keplr extension**,
/guides/cosmos-hub — the user: "review cosmos hub guide and add instrcutions". The team made a new row that morning,
"Stake ATOM with Keplr" (Status Soon, Step 7, Time 3, its seven captures at the house sizes, the template's sample words in
step 1 and their own step names: "Press start staking", "Search Encapsulate and select", "Check numbers and press stake",
"Enter numbers and stake", "Unlock wallet", "Approve the transaction", "Confirm your stake"), beside the empty row made
from the template on 2026-10-05, "Delegate ATOM with Keplr" (one sample step, no captures). The words are Lumera's,
Terra's and Agoric's with the ATOM facts (10% commission, 21 days, every block, `cosmosvaloper1p8uxq4ska2psv2k8wknljh568k5qfnwt0m3udk`
as step 2's press-to-copy), the step names the house ones, steps 5 and 6 linked to keplr.app (step 5 had
`wallet.keplr.app/`). Two changes from the siblings, for what the captures show: step 1 says "the page shows" (this
capture has no Staking tab), and step 2 leaves the unstaking period's number out, because Keplr's Stake to shows "21-24
days" there; step 3's panel says 21 days. Step 6's fee is "a fraction of a cent" (Keplr: 0.001843 ATOM, < $0.01). The row
was renamed "Delegate ATOM with Keplr", the verb of every Keplr guide but Sommelier's; Time 4; its Lede, description and
`meta:title` "Cosmos Hub staking guide - Encapsulate"; Live. The empty 10-05 row was archived (in Notion's trash;
`backups/delegate-atom-with-keplr-placeholder-2026-10-28.json`). The page made in Super with its canonical line, the card
made (`og_cards.py guides --only cosmos-hub`), and the chain page's "Delegate with Keplr" now opens the guide (it opened
Keplr's Stake to on our validator). Checked live: built, seven steps linked, every Watch out and the address pressed at
1440 and 390, `#step-4` lands on Enter an amount as Terra's does. Old values `backups/stake-atom-with-keplr-guide-2026-10-28.json`

**Pharos (2026-11-11): "Stake PROS with MetaMask", eleven steps (nine at first) on Faroo's Native Stake page (app.faroo.xyz/native-staking)
with the MetaMask extension**, /guides/pharos (/guides/pharos-metamask since 2026-12-08, below). The user: "check pahros guide and adx the isntrcitions". The team made a new
row that morning, "Stake Pharos with Metamask" (Soon, Step 9, Time 3, nine captures at the house sizes, its own step names,
the template's sample words in step 1, Links only on steps 1 and 3). Beside it was the empty row made from the template on
2026-11-05, "Stake PROS with MetaMask" (one sample step, no captures). The team chose Faroo, not our Pharos Staking Hub
that `docs/todo.md` had planned. Faroo's Native Stake delegates straight to the chain's staking contract: MetaMask's
"Interacting with 0x41000…00000" is `0x4100000000000000000000000000000000000000`. Faroo's row shows our pool's owner
(0xEa45…991B = `0xEa452Aed…991B`) and our 10% commission. The words are Espresso's and Monad's, with Pharos's facts:
- the minimum is 1 PROS;
- a stake activates at the next epoch, within four hours, which the Delegate window shows as Activation epoch;
- rewards come every epoch and don't compound by themselves;
- unbonding is 14 days.

Step 7's Watch (5 until the afternoon) is the pool ID as a press-to-copy. Faroo's search finds only us by it, and by the owner address too
(checked in headless Chrome). Step 10's Watch repeats Faroo's own note that its reward payouts and compounding are "awaiting
verification". Steps 7 and 8 link `?q=encapsulate`, the address their captures were taken at.

The row was renamed "Stake PROS with MetaMask" (the ticker, as every guide). It got Time 4, its Lede, description and
`meta:title` "Pharos staking guide - Encapsulate", and went Live. The page was made in Super with its canonical line, and
the card made (`og_cards.py guides --only <row id>`). The chain page's "Delegate with MetaMask" now opens the guide; it had
opened our hub's page for our pool. Checked live: built, nine steps linked, `#step-4` lands, every Watch out and the pool ID
pressed at 1440 and 390.

`guide_press.mjs` reported step 3's Watch out "did not open" at both widths. Espresso's live guide failed every step in the
same session's run. A real press after the page settles opens it: step 3 settles 24px from where the script scrolls it, and
the script presses before snap.js has moved it. The empty 11-05 row was archived at the user's word, once auto mode had refused it on its own (in Notion's trash;
`backups/pharos-guide-empty-row-2026-11-11.json`). Old values
`backups/stake-pharos-with-metamask-guide-2026-11-11.json`.

**The network step, added the same afternoon.** The team's wallet already had Pharos, so a first-time reader's network
request was missing; asked for it, the team added two rows: 5 "Switch to Pharos Mainnet" (Faroo's top bar reads Wrong
Network, the button is under Your position) and 6, MetaMask's "Add Pharos" (Request from app.faroo.xyz, RPC
rpc.pharos.xyz, which answers chain ID 1672 and is the endpoint `notion/chain-pages.json` reads Pharos from). Step 6 was
"Confirm in the wallet", renamed "Add Pharos to MetaMask" beside step 9's "Confirm in MetaMask". Step 5's Watch says
to go straight on to step 7 when Faroo shows no Wrong Network; step 6's names the two lines to check. The row went to
Step 11, Time 5, "Eleven steps…"; the content job and `og_cards.py` made the card again. Step 6's capture is
848 × 1855, not the house 720 × 1576, but the same shape, so the frame shows it whole. `guide_press.mjs` failed most
Watch outs at 1440 that hour, Monad's untouched guide as much, and passed at 390; a press after the page settles opened
all ten at both widths.

**Supra (2026-11-18): "Stake SUPRA with StarKey", eleven steps in the StarKey extension** (starkey.app), /guides/supra.
The user: "check supra guide and add isntuctions". The row had been Soon since the template (Step 11, Time 6). The team
had added eleven captures with their own step names. Steps 9 and 10 had no Step number, and no step had a Surface, a Link
or words.

The captures:
- **Seven are StarKey's popup at 720 × 1200** (360 × 600). Their file names say "(Slush unlock)", the device IOTA's came
  from.
- **The other four are 971 × 1619**, the same shape. They are steps 5, 6, 7 and 11, the screens that name our pool, and
  they were edited outside StarKey to read "Encapsulate". Their file names are an image tool's ("Encapsulate validator
  name cleanup", "Centered Encapsulate staking card"). On step 11 the name sits centred where StarKey sets it left.
- **What StarKey shows is "Encapsulate (fka KingSuper)"**, its own label for our pool. validator-research's tracker row
  34.1 asks Supra to change it. Until StarKey ships the change, a reader sees the old name. The words say Encapsulate,
  and step 5's Watch gives the address.
- **The numbers on the edited four match the chain**: the 38.72% commission (`operator_commission_percentage` 3872,
  intended) and 0x15ac…cd3a.

The words are IOTA's and Mina's, with Supra's facts:
- the minimum is 1 SUPRA;
- the network fee comes on top of the amount (0.912 SUPRA for this stake);
- the stake starts earning at the next epoch, which the success screen counts down;
- a reward comes every epoch, about 2 hours, and compounds by itself;
- unstaking takes up to 48 hours.

Step 5's Watch is the pool address as a press-to-copy. Step 7's Watch says to check the pool on the form, because
StarKey's last two screens (the warning and the review) don't name it.

The guide has a 360:600 frame of its own (guide.css, `#page-guides-supra`, v434), as IOTA's has. The Lede now says
"Eleven steps in the StarKey extension…"; it said "and its dashboard", but every capture is the extension. The guide
went Live, and its noindex came off (the canonical line alone). The removal of 2026-10-28 was cancelled and indexing
requested. The card was made, and the chain page's "Delegate with StarKey" now opens the guide; it opened starkey.app.

A Soon guide's head shows no chain or wallet mark: guide.js takes them from /guides' gallery, which lists only Live
guides. They appeared once it went Live.

**`guide_press.mjs` now presses from the snapped step.** It brings each step to the top, waits until the control stops
moving, and only then presses. The old script centred the control and pressed while snap.js glided back. At 1440 that
glide moved the page from scrollY 4310 to 3600 and put the address 240px under the fold. The old script failed Supra's
steps 1, 4 and 5 at 1440 and passed at 390, the same "flaky at 1440" seen on Monad and Pharos. With the new one,
everything passes: built, eleven steps linked, every Watch out and the address pressed at 1440 and 390. Old values
`backups/stake-supra-with-starkey-guide-2026-11-18.json`.

**Vara (2026-11-30): "Stake VARA with SubWallet", seventeen steps in the SubWallet extension** (subwallet.app),
/guides/vara (/guides/vara-subwallet since 2026-12-07, below). The user: "add instrctuins for vara guides". The team made the row on 2026-11-27 ("Stake Vara with
Subwallet", Soon, no Step, Time or Lede) with seventeen captures and their own step names. The numbers were tangled:
two rows had no Step, and 06 to 09 each came twice. **The capture file names carry SubWallet's own numbering**
("(guide-extension) (N).png", 0 to 20, with gaps), and that order is the flow, so the steps follow it. All seventeen
are the side panel at 720 × 1576, the house wallet frame; no CSS.

- **SubWallet ticks two validators of its own** ("SubWallet Validator" and "…/002", under Recommended) before the reader
  picks. The team's captures untick both (steps 6 and 7), so the guide keeps those two steps, and step 6's Watch says
  why: a validator left ticked is backed too. Step 10's Watch says Apply should read 1.
- **The team's stake, read on-chain** (`@polkadot/api` from `~/IdeaProjects/polkadot`, wss://rpc.vara.network): the
  account kGjPiU…YowoGY nominates Encapsulate alone, 50 VARA bonded and active, payee Staked (so rewards compound, as
  SubWallet's intro says). Sent in era 2468, it backed us from era 2469, the next one.
- **SubWallet's validator search matches the address as well as the name** (`searchFunction` in
  `EarningValidatorSelector.tsx`, Koniverse/SubWallet-Extension), so step 9's Watch is our stash as a press-to-copy:
  pasted in the search, only ours comes up. SubWallet's confirm screen reads "1 selected validator", not the name, so
  step 11's Watch is to check Encapsulate on the form first, as Supra's step 7.
- **SubWallet's glyph in the Wallet Set was broken**: made on 2026-09-16 from the app icon, it carried half the icon's
  grey gradient tile behind the S, on every badge (the head, the picker, the card). Made again with `make_glyph.py` from
  SubWallet's own `subwallet-monochrome.svg` (`packages/webapp/public/images/projects/`), alpha mode, 9.7%; the old file
  is the row's second file and in `backups/wallet-subwallet-glyph-old-2026-11-30.png`.

The facts are the chain page's (`notion/chain-pages.json`): the minimum is 50 VARA (SubWallet's "Minimum active stake",
`minNominatorBond`), keep 1.5 VARA free for the fees (SubWallet's own note), our 5% commission, the stake backs us from the
next era or the one after, rewards every era (about 12 hours) once that era's payout is claimed, unstaking 7 days, then
a withdraw. The row was renamed "Stake VARA with SubWallet" and got Step 17, Time 8, its Lede and description
(`meta:title` was already "Vara staking guide - Encapsulate"). It went Live. The page /guides/vara was made in Super with
its canonical line, the card was made, and indexing was requested. The chain page's button is now "Delegate with SubWallet"
to the guide (it was "Delegate with Vara Staking", to staking.vara.network). Checked live: built, seventeen steps linked,
`#step-4` lands, the head shows Vara and SubWallet, every Watch out and the address pressed at 1440 and 390.

**Vara's second guide (2026-12-07): "Stake VARA with Polkadot.js", seventeen steps on Vara's staking dashboard
(staking.vara.network) with the Polkadot.js extension**, /guides/vara-polkadot-js. The user: "add isntructions for vara
second guide". The team made the row ("Stake Vara with PolkadotJS", Soon, Step 17, Time 4, no Lede) with seventeen
captures and their own step names, and a new Wallet Set row, "PolkadotJS", with no glyph.

- **The dashboard is Avail's** (the same staking dashboard, Vara's build), so the words are Avail's, with Vara's facts:
  Browse Validators from Nominate instead of the menu, heart Encapsulate, then From Favorites. Its search takes our
  address as well as the name (checked on the live dashboard: about 30 validators over two pages, then Encapsulate alone
  for either), so step 7's Watch is our stash as a press-to-copy.
- **Polkadot JS is listed under Developer Tools**, at the bottom of the Connect window, open by default (checked live).
  Polkadot.js has no unlock step: it asks for the account's password only to sign (step 16).
- **The wallet is "Polkadot.js"**: the Wallet Set row was renamed from the team's "PolkadotJS" (the extension calls itself
  polkadot{.js}, the dashboard Polkadot JS) and got its glyph, made with `make_glyph.py`, badge mode, from the
  extension's own `packages/extension/public/images/pjs.svg` (polkadot-js/extension): the white mark of the orange disc,
  6.3%. Surface "In the Polkadot.js extension", linked to https://polkadot.js.org/extension/, the address the dashboard
  gives.
- **The captures:** fifteen of the dashboard at 2800 × 1576 and two of the extension's popup at 720 × 1576, the house
  frames, no CSS. Step 13's ("Encapsulate_Continue_1400x788.png") is 1400 × 788: the right shape at half the size, so it
  fills the frame a little soft; an optional retake.
- **The team's nomination, read on-chain** (`@polkadot/api`, wss://rpc.vara.network): kGhoC9…G7LUNC nominates Encapsulate
  alone, 50 VARA bonded and active, payee Staked, submitted in era 2486.
- **Two paths, as Starknet's**: the SubWallet page moved to /guides/vara-subwallet (Super's `update_page` path, with its
  redirect; its canonical head rewritten), the new one is /guides/vara-polkadot-js, and **/guides/vara 308s to SubWallet**.
  Each has its own `meta:title`, "Vara staking guide with <wallet> - Encapsulate". The chain page's button stays
  "Delegate with SubWallet". /guides#vara offers both wallets, and each guide's "Next" skips the other.

The row got Name "Stake VARA with Polkadot.js", Step 17, Time 8, its Lede and description, and went Live; the page was
made in Super with its canonical line, the card was made, and indexing was requested for both new paths. Checked live:
built, seventeen steps linked, `#step-4` lands, the head shows Vara and Polkadot.js, every Watch out and the address
pressed at 1440 and 390. Old values `backups/stake-vara-with-polkadotjs-guide-2026-12-07.json`, the read-back
`backups/stake-vara-with-polkadot-js-guide-2026-12-07.json`.

**Sui's second guide (2026-12-14): "Stake SUI with Nightly", eight steps in the Nightly extension**,
/guides/sui-nightly. The user: "add isntrcutons for sui new guide". The team made the row ("Stake Sui with Nightly", Soon,
Step 8, Time 4, the template's Lede, no Networks set or Wallet Set) with eight captures of Nightly's side panel at
720 × 1576, the house frame, and their own step names; step 6 had no Step number. Nightly was the second Sui wallet
recommended on 2026-12-09 (listed on sui.io's Get Started page).

- **Staking is in the wallet**, as Bramble's: Stake on the home screen opens Regular staking **on a validator Nightly
  picks** (InfStones in the captures), so step 3's Watch says to change it; Change Validator → Choose a Validator,
  whose search finds us by "enca"; Create position; "Successfully staked"; Stake again shows Active positions, Total
  staked (SUI). **No confirm screen**: the captures go from Create position straight to the success screen, so step 5's
  Watch is the last-chance check. Nightly's extension is not installed on this Mac, so that rests on the captures.
- **Read on-chain** (graphql.mainnet.sui.io, `StakingRequestEvent`): the team's stake is
  `5viKJVt8Dg2MWoyzyyADd5MQbcaJjZXynNUj3Q1wK4jA`, 2026-12-11 11:15 UTC, epoch 1338, 10 SUI from
  `0xeac32a78…1a4209ec` to our validator, one `0x3::sui_system::request_add_stake` call (Sui's own staking, the StakedSui
  stays in the wallet). Gas 100,000 computation + 888,166,400 storage − 887,773,614 rebate = 0.000492786 SUI, exactly the
  Fee line on step 5's capture, so the Watch quotes "0.0005 SUI". The balance fell 12.332473 → 2.331981 (step 7). Sui's
  JSON-RPC (publicnode) is retired in favour of gRPC; GraphQL answers the events and the transaction.
- **The wallet is "Nightly"**: a new Wallet Set row, its glyph the fox head of nightly.app's own `logo.svg` (the
  wordmark cropped off by the viewBox, fill set to black), `make_glyph.py`, alpha mode, 11.0%. Surface "In the Nightly
  extension", linked to https://nightly.app/.
- **Two paths, as Starknet's, Vara's and Pharos's**: the Slush page moved to /guides/sui-slush (`update_page` path with
  `createRedirects`, its canonical head rewritten), the new one is /guides/sui-nightly with its canonical line, and
  **/guides/sui 308s to Slush**. `meta:title` "Sui staking guide with <wallet> - Encapsulate" on each (Slush's had been
  "Sui staking guide - Encapsulate"). The chain page's button stays "Delegate with Slush" and now links /guides/sui-slush.

The row got Name "Stake SUI with Nightly", Step 8, Time 4, "Eight steps in the Nightly extension …", its links to Sui and
Nightly, and went Live; the card made by site-data's content job. Checked live: built, eight steps linked, `#step-4`
lands, the head shows Sui with the fox, every Watch out and the address pressed at 1440 and 390, /guides#sui offers
Nightly and Slush ("29 chains · 28 guides"); Slush still builds at its new path (ten linked). Indexing requested for both
paths. Old values `backups/stake-sui-with-nightly-guide-2026-12-14.json`, the read-back `…-2026-12-14-2.json`.

**NEAR's second guide (2026-12-14): "Stake NEAR with Intear", seven steps in Intear's web wallet**, /guides/near-intear.
The user: "add instrcutiosn for new guide", "new neqar guide". On 2026-12-11 I had advised skipping a second NEAR guide
(HOT's list leaves us out, Trezu hides pools that produce no blocks, Intear is a beta with few users); the team made it
with Intear anyway, so it was converted. The row ("Stake Near with Intear", Soon, linked to NEAR and to a new Wallet Set
row "Intear" with no glyph) came with seven captures at 720 × 1576 and the team's step names.

- **Staking is in the wallet**, as Meteor's: Stake on the home screen → Stake with a Validator, which lists liquid
  staking first (Meta Pool, RHEA; step 3's Watch steers to Native Staking) and every current validator below; the
  search at the top right finds us by "encap" (Intear matches a pool's address or name, and a full address that is not
  in the list); Stake on our row opens `/stake/encapsulate.pool.near/stake`, which step 5 links straight to.
- **Read in Intear's code** (github.com/INTEARnear/wallet, `web/src/pages/stake.rs`): Stake queues one
  `deposit_and_stake` call with **no confirm screen** (the queue asks nothing), so step 5's Watch is the last check;
  **MAX fills the balance less 0.01 NEAR** for the fee; Close goes back to /stake (step 7); **Withdraw** appears on the
  pool's row once unstaked NEAR unlocks, with a countdown before. Its epoch is 43,200 blocks at 600 ms, the chain's own
  (measured 0.60 s a block, 7.2 hours an epoch, so Meteor's "about 7 hours" and "22 to 30 hours" still hold).
- **Read on-chain** (FastNEAR RPC): the team's stake is `2BnrKuNt3f49mgNrEWbRgp86YzmpcNx3QAffGwQcFgrJ`, 2026-12-14
  11:09 UTC, `encapsulateguide.near` → `encapsulate.pool.near`, `deposit_and_stake` with 10 NEAR, 0.000524 NEAR burnt;
  the pool reports 10.0000004 NEAR staked for the account. Intear shows no fee line, so step 6 says "about 0.0005 NEAR".
  The pool's fee is 5/100, as the captures and the Networks set say.
- **The wallet's glyph** is Intear's drop from the repo's `web/public/favicon.svg`, fill set to black, `make_glyph.py`
  alpha mode. It is a line drawing, so its opaque share is 3.4%, under the spec's 5–13%: passed with `--allow-filled`
  after a look beside Nightly's fox at the same size.
- **Two paths, as Sui's, Starknet's, Vara's and Pharos's**: Meteor moved to /guides/near-meteor (redirect created, its
  canonical head rewritten), the new page is /guides/near-intear, and **/guides/near 308s to Meteor**. `meta:title`
  "NEAR staking guide with <wallet> - Encapsulate" on each (Meteor's had been "Near staking guide - Encapsulate"). The
  chain page's button stays on Meteor and now links /guides/near-meteor.

The row got Name "Stake NEAR with Intear", Step 7, Time 4, "Seven steps in Intear's web wallet …" and went Live; the
card made by site-data's content job. Checked live: built, seven steps linked, `#step-4` lands, the head shows NEAR with
the drop and "Seven screens", every Watch out and the address pressed at 1440 and 390, /guides#near offers Intear and
Meteor ("29 chains · 29 guides"); Meteor still builds at its new path (eight linked). Indexing requested for both paths.
Old values `backups/stake-near-with-intear-guide-2026-12-14.json` (rebuilt from the first fetch's printout: the read-back
overwrote the file), the read-back `…-2026-12-14-2.json`.

**Pharos's second guide (2026-12-08): "Stake PROS with Anvita Mate", seventeen steps (sixteen until 2026-12-11) in the Anvita Mate app, its page in
your browser and the MetaMask extension**, /guides/pharos-anvita-mate. The user: "add instrctuiosnf or anvita mate pharos
guide". The team made the row ("Stake Pharos with Anvitamate", Soon, Step 16, no Time or Lede, Wallet Set MetaMask) with
sixteen captures and their own step names; step 15 had no Step number.

- **Anvita Mate is the native staking Pharos Port points to.** Port's /stake reads Native staking "Live": "Set it up once
  in Anvita Mate", and its Get Anvita Mate button leads to `mate.anvita.xyz/?invite_code=PORTMATE` (read from Port's
  script; the leave dialog was not accepted). On 2026-11-06 Port had said "Coming Soon". Anvita Mate is a desktop AI
  workbench (Electron, bundle `xyz.anvita.mate`; 0.1.5 on this Mac since 2026-12-01). Its Pharos Staking page lists every
  validator, and signing is handed to the browser: Open in Browser opens a page Anvita Mate serves on 127.0.0.1 (port
  51830 in the captures), which picks the wallet and asks MetaMask to connect, sign a message (no fee) and confirm the
  stake. MetaMask names that page 127.0.0.1 and marks it HTTP; steps 5, 8 and 9 say why.
- **Read on-chain** (rpc.pharos.xyz, logs around the capture time): the team's stake is
  `0x0049cfc8…5b58`, 1 PROS from 0x9FBe…07ee straight to the staking contract `0x4100…0000`, our pool
  `0x6d565aee…f926`, epoch 2163; its authorization is `0x1273c2a8…5cd9`, the same contract, our pool, operator
  `0x2AcADACbf11947b2fE488AD35631B1480D814790` (an EIP-1967 proxy contract) until 2027-01-06. So auto-compounding is the
  staking contract's own per-pool operator grant, not Anvita Mate holding anything; MetaMask's "Interacting with
  0…0000000000" is the staking contract, as Faroo's "0x41000…00000" was.
- **No search**: the Validators List has none (the team's step 2 said "Search for encapsulate"), so step 2 is Find
  Encapsulate, and its Watch gives our owner address in full as a press-to-copy beside the list's 0xEa45…991B.
- **Steps 12–15 are compounding**, optional: Portfolio's Compounding switch, Authorize Auto Compounding (30 to 365 days),
  Open in Browser again, and a MetaMask request with no amount.
- **The wallet is "Anvita Mate"**: a new Wallet Set row, since two Pharos guides on MetaMask would give the picker two
  "MetaMask" choices (guides.js matches a guide by its wallet's name). Its glyph is the app icon's visor (the dark oval
  with its two eyes cut out), made from `Contents/Resources/Anvita Mate.icns` and `make_glyph.py`, alpha mode, 10.5%.
  Surfaces "In the Anvita Mate app" and "On Anvita Mate’s browser page" both link https://mate.anvita.xyz/ (the page's own
  127.0.0.1 address is one computer's), MetaMask's https://metamask.io/.
- **The captures:** ten of the app (steps 1–4, 11–14, 16, 17) and seven of MetaMask's side panel and the browser page
  (5–10, 15) at 720 × 1576. No CSS. The nine were first 1400 × 788, the house shape at 1×, soft in the frame (counted
  2026-12-09, it had said ten); **the team retook them on 2026-12-11 at 2048 × 1152** (16:9, the same screens and
  rings, real detail past 1×, new file names such as `Pharos_Staking_Annotated_Original.png`). Super serves them at
  1600 × 900, as it serves every guide's 2800 × 1576 (`notion/guide-screenshots.md`, "Super serves 1600 wide"), so on
  the site they now match the other guides; checked live at 1440 (step 1's frame 994 × 558, the new file).
- **Step 17, "Confirm your stake is active" (2026-12-11).** The user: "pharos guide step 17 add it". The team added
  the row with its name and one capture, `Encapsulate_Row_Epoch_2183_Annotated.png` (2048 × 1152, the row ringed):
  Portfolio at epoch 2183, twenty epochs after the stake, Effective Principal 1, Pending 0, Unclaimed Rewards 0.000997,
  Compounding still on. Its words are the Faroo guide's last step with Anvita Mate's labels. **Compounding had added
  nothing**: the operator contract `0x2AcADACb…4790` is called by one account (`0x37908f01…b794`, method `0x8ff237a4`)
  every epoch, at :38 past each four-hour boundary, with a list of (pool, delegator) pairs, and in all 96 calls from
  2026-11-25 to 2026-12-11 the list held one or two delegators earning about 0.1–0.3 PROS an epoch, never the team's
  1 PROS stake nor our pool (`api.socialscan.io/pharos-mainnet/v1/explorer/address/<operator>/transactions`, each input
  read from rpc.pharos.xyz; the RPC's `eth_getLogs` takes 1,000 blocks at most, about 16 minutes). So small rewards
  wait, and step 17's Watch says so and points to Claim. Step 16 had said the stake "moves to Effective Principal"
  and that rewards "are added to your stake": it now ends at "Your PROS join our stake at the next epoch, within four
  hours", and step 17 shows the rest. The page's FAQ could not be read: the app's Pharos Staking screen is a live web
  page, not in its bundle. The row: Step 17, Time 8 (8.5 to the even), "Seventeen steps …"; the card redrawn by
  site-data's content job. Checked live: seventeen linked, every Watch out pressed at 1440 and 390, `#step-17` lands.
  Read-back `backups/stake-pros-with-anvita-mate-guide-2026-12-11-2.json` (before) and `…-3.json` (after).
- **Two paths, as Starknet's and Vara's**: the Faroo guide moved to /guides/pharos-metamask, the new one is
  /guides/pharos-anvita-mate, and **/guides/pharos 308s to MetaMask**. `meta:title` "Pharos staking guide with
  <wallet> - Encapsulate" on each. The chain page's button stays "Delegate with MetaMask".
- **Anvita Mate's own site** (mate.anvita.xyz, read in headless Chrome) still lists its three downloads as "Coming soon",
  with Port's invite code too; the team installed it some other way. Step 1's Watch sends readers to mate.anvita.xyz, the
  only address Port gives.

The row got Name "Stake PROS with Anvita Mate", Step 16, Time 8, its Lede and description, and went Live; the page was
made in Super with its canonical line, the card made, the chain page refreshed so its button links /guides/pharos-metamask,
and indexing requested for both new paths. Super refused every write for about 45 minutes that morning ("could not load
library … plpgsql.so", reads fine); retried until it took. Checked live: built, sixteen steps linked, `#step-4` lands,
/guides#pharos offers Anvita Mate and MetaMask, every Watch out and the address pressed at 1440 and 390. Old values
`backups/stake-pharos-with-anvitamate-guide-2026-12-08.json`, the read-back
`backups/stake-pros-with-anvita-mate-guide-2026-12-08.json`.

**Starknet's third guide (2026-12-11): "Stake STRK with Bramble", ten steps in the Bramble extension**,
/guides/starknet-bramble. The user: "add dinstrcutions for starknet guide bramble wallet". The team made the row on
2026-12-08 ("Stake Starknet with Bramble", Soon, Step 10, Time 5, the template's Lede and description, Wallet Set a new
"Bramble" row with no glyph) with ten captures, all 720 × 1576, and their own step names.

- **Bramble** is a Starknet wallet extension (Chrome Web Store "Bramble: Starknet Wallet", offered by Starknet Holdings,
  0.10.11 of 2026-11-28, 456 users; site bramble.fi): private balances (STRK20 shielding), Ledger, multisig. Its staking
  is in the wallet: STRK → See more about STRK → Stake → All validators (address, commission, 30-day uptime, delegated)
  → the validator → amount → a confirmation that names the validator's full address and the most the fee can be. No
  dashboard and no separate signing window: Confirm signs. The first flow with no website at all since Supra's.
- **Read on-chain** (starknet-rpc.publicnode.com; api.cartridge.gg answered 502 that morning): the team's stake is
  `0x34b10cf8…40d9` at block 19,285,297, 2026-12-10 12:11:35 UTC, from account `0xa3e41d85…9196`: `approve` of exactly
  10 STRK on the STRK token for our pool `0x04e828f5…b3f6`, then `enter_delegation_pool` with the account itself as the
  reward address. Fee 0.2457 STRK (Bramble's confirmation said at most 0.6024). Bramble's list shows our 5% and staker
  `0x0359…df2a`, as `chain-pages.json` has them.
- **No search** in the captures (the list is scrolled to us), so step 5 is Find Encapsulate with our staker address in
  full as its press-to-copy, StarKey's pattern. Step 9's capture has Type set to Staked ("1 of 5 transactions"), so the
  step says to set it. Step 10 says rewards are claimed to this account: Bramble sets no other reward address.
- **The wallet is "Bramble"**: the team's Wallet Set row, given its glyph — the bird of bramble.fi's own
  `favicon.svg` (`currentColor` set to black), `make_glyph.py`, alpha mode, 10.9%. Surface "In the Bramble extension",
  linked to https://bramble.fi/.
- **A third path**: /guides/starknet-bramble beside /guides/starknet-ready-x and /guides/starknet-braavos;
  /guides/starknet still 308s to Ready X, and the chain page's button stays "Delegate with Ready X". `meta:title`
  "Starknet staking guide with Bramble - Encapsulate". The picker offers Bramble, Ready X and Braavos for Starknet.
- **The words were written with `scripts/write_guide.py`**, in the repo since this guide: the scratchpad copy that wrote
  every guide since Supra's was lost to a cleanup between 2026-12-09 and 12-11.

The row got Name "Stake STRK with Bramble", Step 10, Time 5, its Lede and description, and went Live; the page was made in
Super with its canonical line, the card made (`og_cards.py guides --only 430e800a513880bca359ed349051bcf3`), the content
job run. Checked live: built, ten steps linked, `#step-4` lands on Press Stake, every Watch out and the address pressed at
1440 and 390, the head's title, description, card and canonical the new ones. Old values
`backups/stake-starknet-with-bramble-guide-2026-12-11.json`.

**`guide_steps.py` keeps every backup now.** Its read-back after writing overwrote the morning's backup (same slug, same
date), and two rows sharing a Step overwrote each other's capture in the downloads. A second run the same day writes
`…-2.json`, and a repeated Step gets its row id's tail in the file name. The first backup was rebuilt from the first
read-out: `backups/stake-vara-with-subwallet-guide-2026-11-30-original.json`.

**Chain4Energy (2026-12-01): "Delegate C4E with Keplr", ten steps on C4E's own staking dashboard
(wallet.c4e.io/staking) with the Keplr extension**, /guides/chain4energy. The user: "add isntrcutions for chainfor enegery
and avail guides". The team had made the row ("Stake Chain4Energy with Keplr", Soon, Step 10, Time 3, no Lede) with ten
captures and their own step names; only steps 1 and 4 had a Link, and step 4's was wallet.keplr.app for an extension step.

- **The captures** are the house frames, no CSS: seven of the dashboard at 2800 × 1576, three of Keplr's side panel at
  720 × 1576.
- **The dashboard asks you to accept its Terms & Conditions and Privacy Policy** before any wallet connects (step 2);
  its search by name finds only us ("encap", step 7), and step 7's Watch gives our valoper as a press-to-copy.
- **The team's delegation, read on-chain** (cosmos.directory's REST): c4e1lz32…xv8pra delegates 10 C4E to us.
- **Step 10's ring is on our row under Validators**, not on Your delegations, which the step is about: an optional
  retake, reported.
- The facts are the chain page's: our 10% commission, rewards every block that wait to be claimed, and 21 days to
  unstake (the dashboard's own red note says the same).

The row was renamed "Delegate C4E with Keplr", as the other Keplr guides are, and got Time 5, its Lede, description and
`meta:title` "Chain4Energy staking guide - Encapsulate". It went Live. The page /guides/chain4energy was made in Super
with its canonical line, the card was made and indexing was requested. The chain page's button, "Delegate with Keplr",
now opens the guide; it opened our validator on DTEAM's explorer.

**Avail (2026-12-01): "Stake AVAIL with SubWallet", nineteen steps on Avail's staking dashboard (staking.avail.tools)
with the SubWallet extension**, /guides/avail. The team made a new row, "Stake Avail with Subwallet" (Soon, no Step,
Time or Lede), with nineteen captures and their own step names; the last row had no Step. Beside it is the old row,
"Stake AVAIL with SubWallet" (`220e800a…`, the old slides: fourteen SVGs in a database with no step properties), which
Super's /guides/avail served.

- **The page now serves the new row**: Super's `update_page` re-pointed /guides/avail at `429e800a…80fc`. The old row
  (Soon, named the same, no Super page) was archived on 2026-12-02 (the user: "yeah remove the old one"), with its
  slides inside it; /guides was refreshed and shows the one card. It can be restored from Notion's trash; its values
  are in `…-2.json` below.
- **staking.avail.tools is Avail's own**: avail.tools is Avail's tools domain (faucet.avail.tools in its docs,
  telemetry.avail.tools and its RPCs in its repos), and staking.avail.tools serves the same build, byte for byte, as
  staking.availproject.org, the address Avail's docs give. The captures and SubWallet's connect screen show the first,
  so the Links do; step 1's Watch names both.
- **The captures:** fifteen of the dashboard at 2800 × 1576, and four of SubWallet's popup at 760 × 1200 (380 × 600;
  their file names say "(NEAR wallet)", the device). The guide got a 380:600 frame of its own (guide.css,
  `#page-guides-avail`, v436).
- **The team's nomination, read on-chain** (`@polkadot/api`, wss://avail-rpc.publicnode.com): 5FvRvz…uB51P nominates
  Encapsulate alone, 1,000 AVAIL bonded and active, payee Staked (the dashboard's Compound), submitted in era 880.
- **The dashboard nominates through Favorites**: heart Encapsulate (step 10), then From Favorites (step 14). Step 14's
  Watch says the other methods pick validators for you. The search takes an address ("Search Address or Identity"), so
  step 10's Watch is our stash as a press-to-copy. SubWallet's signature request does not name the validator, so step
  17's Watch is to check the summary first.
- **Our payouts on 2026-12-01**: 10 of the last 84 eras unclaimed, the oldest era 857 with about 60 days left
  (history depth 84). Reported to the user.

The facts are the chain page's: the minimum is 1,000 AVAIL, our 20% commission, the nomination counts from the next
era or the one after (24-hour eras), rewards every era once that era's payout is claimed, and 28 days to unstake, then
a withdraw. The row got Step 19, Time 10, its Lede, description and `meta:title` "Avail staking guide - Encapsulate"
(the old row's), and went Live. Its noindex came off (the canonical line alone), the removal of 2026-10-28 was cancelled
and indexing requested, and the card was made. The chain page's "Delegate with SubWallet" now opens the guide; it opened
staking.availproject.org/#/nominate. Old values: the new row as the team left it
`backups/stake-avail-with-subwallet-guide-2026-12-01.json`, the old row `…-2.json`, the read-back `…-3.json`.

Both checked live: built, every step linked (10 and 19), `#step-4` lands, the chain and wallet marks in the head, and
every Watch out and address pressed at 1440 and 390.

**Ika (2026-11-20): "Stake IKA with Slush", nine steps on Inkwell Finance's Stake page
(inkwell.finance/stake?mode=self-managed) with the Slush extension**, /guides/ika. The user: "check ika guide" and "add
isbtrcutions". The team made a new row the evening before, "Stake Ika with Slush" (Soon, no Step, Time or Lede, nine
captures and their own step names, Links on steps 1 and 3). Beside it was the old row, "Stake IKA with Suiet"
(`2cbe800a…`, from the template on 2025-12-16, never converted), which Super's /guides/ika page was attached to.

- **The page now serves the new row.** Super's `update_page` re-pointed /guides/ika at `41de800a…`. The old row was
  archived the same day at the user's word (in Notion's trash; `backups/ika-guide-suiet-row-2026-11-20.json`, the row,
  its blocks and its eight template steps).
- **Inkwell is a front end on Ika's own staking.** It shows up nowhere in a web search, so the team's test stake
  was read on-chain (Sui GraphQL; JSON-RPC is gone from publicnode): one call,
  `0xd69f947d…::system::request_add_stake`, which is `ika_system_package_id_v2` in dwallet-labs'
  `deployed_contracts/mainnet/address.yaml`. The `StakedIka` it made is owned by the staker's own address, and only
  the 10 IKA left the wallet; Inkwell took nothing. Its Self-Managed tab is the one the guide uses (Liquid Staking is
  the other).
- **The captures:** five dashboard ones at 2800 × 1576, four Slush ones at 720 × 1200 (360 × 600). The guide got the 360:600 frame (guide.css, `#page-guides-ika`, beside Supra's, v435).
  Step 2's wallet picker (Dynamic's) carries an orange "Sandbox" tag, and every Inkwell screen reads "DEGRADED" at the
  foot: Inkwell's, reported to the user, not in the words. Step 9's ring is on the team's earlier position (Active,
  epoch 144); a reader's new stake shows as Activating, which the words describe.

The words are Sui's and IOTA's, with Ika's facts: the minimum is 1 IKA; our 10% commission; the stake starts earning
at the next epoch boundary, or the one after if the next committee is already chosen (Inkwell's own words, and
`notion/chain-pages.json`'s); rewards every epoch, about 24 hours, compounding; unstaking up to two epochs, 12 to 36
hours, then a claim. Step 6's Watch is our operator address as a press-to-copy. The row was renamed "Stake IKA with
Slush" (the ticker), got Step 9, Time 4, its Lede and description and `meta:title` "Ika staking guide - Encapsulate"
(the old row's), and went Live. Its noindex came off, the removal of 2026-10-28 was cancelled and indexing requested,
the card was made, and the chain page's button is now "Delegate with Slush" to the guide (it was "Delegate with
Suiet", to the old row). Checked live: built, nine steps linked, every Watch out and the address pressed at 1440 and
390. Old values `backups/stake-ika-with-slush-guide-2026-11-20.json`.

**Zilliqa (2026-10-25): "Stake ZIL with Bearby", eight steps on Zilliqa's staking portal (stake.zilliqa.com) with the
Bearby extension** (bearby.io). Our pool is on the portal's Liquid tab, as Encapsulate with its token encapZIL; steps 6
and 8 link `https://stake.zilliqa.com/?poolId=MHgxMzEx`, which opens our panel (the pool id is base64 of 0x1311). Step
7's Watch is the delegation contract as a press-to-copy, `0x1311059DD836D7000Dc673eA4Cc834fe04e9933C` (the Networks
set's Address): Bearby's confirm sends the ZIL there and labels it Unknown. Step 8: rewards compound into encapZIL
every block, nothing to claim, and the unstake is claimed about 6 days later (the chain page's figure; the portal says
~7 days). The row came with "Enght steps across the Bearby extension and its dashboard" and Time 3; the chain page's
button said "Delegate with MetaMask" (now Bearby, `chain_pages.py --buttons Zilliqa`). Bearby was the one Wallet Set row
without a glyph: made with `make_glyph.py` from bearby.io's `favicon.svg` (a white paw on a gradient disc, rasterised
with ImageMagick, badge mode, 10.1%). The script needs numpy and Pillow, which the system Python lacks: a venv in the
scratchpad. Captures at the house sizes. Old values `backups/stake-zil-with-bearby-guide-2026-10-25.json`

**Starknet has a guide per wallet since 2026-10-23: Ready X and Braavos.** The team made "Stake STRK with Braavos" by
duplicating the Ready X row, with its own nine captures (the Braavos side panel at 720 × 1576: Login, "dApp Connection"
→ Approve, "Sign Transaction" → Sign, "Transaction completed" → OK, in place of Voyager's Stake Successful), the
step names, and step 1's words carried over. The words are mine, Ready X's wherever Braavos shows the same thing.
**Duplicating renamed the Ready X Wallet Set row to "Braavos"** (17:12 UTC, a minute after the copy) — the old Braavos
row was then linked to the new guide, so both rows read Braavos and the Ready X guide's wallet with them; renamed back
the next morning, before Super had picked it up. A duplicated guide row: check its Wallet Set row's name, not only the
relation. **The two paths**: both guides carry the wallet, /guides/starknet-ready-x and /guides/starknet-braavos (the
user: "make url different for both"); the Ready X page was moved (`updateSitePage` path, its canonical head rewritten),
the Braavos page created with its canonical, and **/guides/starknet 308s to Ready X**, the guide it was. Each has its own
`meta:title`, "Starknet staking guide with <wallet> - Encapsulate" (the SEO job writes "<Chain> staking guide -
Encapsulate" only where it is empty, so the two would have shared one). **The picker** (guides.js, v378) keeps a list
per chain, as the Guides Set design does: one guide fills its wallet in, several show every wallet with none picked
under "Pick the wallet you already have installed" — on a phone the pick scrolls that row into view (v379). **A chain in
the address** (v380, the user: "make /guides#starknet open the picker with Starknet selected … for every chain"):
/guides#<chain> — the chain's name or its chain page's slug, any case, a tracker's `?…` tail ignored — picks that chain
on load and on a hash change, as a press would, and brings the panel to the top of the screen (on a phone, then the
card or the wallets into view). A chain with no live guide is not picked; `#block-…` is left to the browser. A press
of the reader's own takes over. Nothing links there yet; the chain page's button could, for a chain with several
wallets. **A guide's
"Next"** skips its own chain's other wallet (guide.js, v378): both Starknet guides go to Terra, Mina's to Ready X, the
first Starknet card in the gallery. The chain page's button stays "Delegate with Ready X". Old values
`backups/stake-strk-with-braavos-guide-2026-10-23.json`, `backups/starknet-guides-rows-2026-10-23.json`.
and `…-guide-row-2026-10-22.json`. 2026-10-21: Mina, nine steps, all in the Auro Wallet extension, each "In the Auro Wallet extension" linked to https://www.aurowallet.com/ — the team had linked step 1 to the Chrome Web Store, and the house link for an extension step is the wallet's site. No amount: Mina delegates the whole balance, which step 6 says. Step 5's Watch names our key `B62qjW…uFaRYY` in full, step 7's must match the Block Producer Address; step 9 says the stake counts after one to two epochs and that we pay the share, less our 5% fee, every two epochs (the chain page's own FAQ). Step 6 had no Step number and capture 8 was not used (8 and 9 are the captures named (9) and (10)). The row had come back Live with its old Step 12, Time 6 and a "Twelve steps … and its dashboard" Lede: now 9, 4, "Nine steps in the Auro Wallet extension", as NEAR's "Eight steps in Meteor's web wallet". **Auro Wallet's popup is 375 × 596** (the user: "the wallet was weird so had to take at 375×596"), captures 750 × 1192, so the Mina guide has a 375:596 frame of its own (`#page-guides-mina`, v363), as IOTA's. Old values `backups/stake-mina-with-auro-wallet-guide-2026-10-21.json`. 2026-10-13: IOTA, seven steps — six in the IOTA Wallet extension, "In
the IOTA Wallet extension" linked to https://www.iota.org/products/wallet, and the last "On explorer.iota.org", linked to the
team's own stake as the capture's file name gives it. There is no approval screen: the form's Stake sends at once, which
step 5's Watch says; step 6 reads the wallet's two countdowns (Staking Rewards Start = the next epoch, Redeem Rewards = the
one after). 8% commission, minimum 1 IOTA, unstaking at once, rewards every 24 hours and compounding — `chain-pages.json`.
The row was Status Soon with a page already in Super (/guides/iota, its canonical, the chain page's button on it): now Live,
Time 3 → 4, a Lede on "the IOTA explorer" (it said "and its dashboard", the description "Four steps"). **IOTA Wallet's popup
is 360 × 600, not 360 × 788**, and its captures came in at that size (720 × 1200): the 360:788 wallet frame cut the sides
off their words ("taking APY"), so **guide.css gives the IOTA guide alone a 360:600 frame** (`#page-guides-iota`, v353;
the user: "just made this change for iota don't for all"). Old values `backups/stake-iota-with-iota-wallet-guide-2026-10-13.json`)
(2026-10-09: Sommelier on the Keplr flow, seven steps written as Passage's with
SOMM, 28 days and `sommvaloper1s0lankh…a8324s2`; step 3 says the APR the captures show is "0% since Sommelier's inflation and
incentives ended", the chain page's own reason. **The guide was named for MetaMask** — "Stake SOMM with MetaMask", Wallet
Set MetaMask, a Lede on "the MetaMask extension", a description of "Nine steps", and the chain page's button "Delegate with
MetaMask" — though MetaMask cannot stake SOMM and every capture is Keplr: now "Stake SOMM with Keplr", Wallet Set Keplr,
`notion/chain-pages.json` and `chain_pages.py --buttons "Sommelier"` "Delegate with Keplr", both cards made again by the
content job; old values `backups/stake-somm-with-metamask-guide-2026-10-09.json`) (2026-10-08: Passage on the Keplr flow; Gravity Bridge and ixo are seven steps on **ping.pub**
with Keplr — "On ping.pub", every page step linked to `https://ping.pub/<chain>`; Gravity's step 3 warns that its form's unit
was ugraviton, a millionth of a GRAV (its captures 1–3 and 6–7 are from two accounts); ixo's rewards are paid once a day; the
rows said nine (Passage) and six steps — all three are seven now, Time 4, new ledes and cards; old values
`backups/passage-gravity-ixo-guides-2026-10-08.json`; the run itself is now written down in `notion/new-row-checklist.md`)
(Lumera, 2026-10-06: seven steps, the Terra and Agoric flow, 10% commission; step 1 reads exactly as Terra's and Agoric's (the
user, 2026-10-06: a clause on the capture's "Open Keplr to approve request(s)" made it longer than its siblings); Lumera has no price in Keplr, so the fee is given in LUME; the
description said "Eight steps"; old values `backups/lumera-guide-2026-10-06.json`) (NEAR,
2026-10-05: eight steps in Meteor's web wallet at wallet.meteorwallet.app — no separate extension or confirmation window; the
Watch notes carry the two traps the captures show, "Stake Now & Start Earning" staking with Dew Finance and the form opening
on Meteor Pool, and the unlock as 22–30 hours though Meteor quotes 48–72; the Lede no longer says "extension and its dashboard";
old values `backups/near-guide-2026-10-05.json`) (2026-10-02:
seven steps each on the Keplr Dashboard with the Keplr extension, written from the team's captures; step 3 links Keplr's
staking window with our validator already open, the address the capture itself was taken at — Agoric's is the current
"Encapsulate" `agoricvaloper1p8uxq4…`, 9%, not the old "fka KingSuper" one; old values
`backups/terra-guide-2026-10-02.json`, `backups/agoric-guide-2026-10-02.json`) (2026-09-29: nine steps on
stake.espresso.network with MetaMask). For Espresso the team put the captures and step names in the slide database and
the user asked for the instructions to be written from the captures: each capture was looked at, and Name, Body,
Watch, Surface ("On stake.espresso.network" / "In the MetaMask extension") and Link written per step, the facts
checked against `notion/chain-pages.json` (minimum 1 ESP, fees in ETH, rewards per block we propose and claimed by
hand, 7 days to undelegate); the Lede names Espresso's dashboard, the card was made again. Old values:
`backups/espresso-guide-2026-09-29.json`. **Open with the team:** capture 4 rings Approve while the amount reads 0 —
the words say to type the amount first, so the capture wants retaking with an amount in.
**Monad (2026-09-30, rewritten 2026-10-02): eleven steps on MonadVision's MySpace → Stake with MetaMask** (the team
added "Switch the validator" as step 2 the same day: the ⇄ on the Validator line; step 3 is the search and the pick). The team
retook the captures with Encapsulate chosen (the first set showed MonadVision, the page's default) and split them into
ten; the words were written again from each capture (old values `backups/monad-guide-2026-10-02.json`): the amount,
choosing Encapsulate through the ⇄, Connect Wallet, MetaMask in the list, unlock, connect, Stake, confirm, the
success notice, the dashboard. Two Watch notes come from what the captures show: MetaMask names the staking contract
**"BSC: Validator Set"** — the label it has for `0x…1000` on BNB Chain, where that address is BSC's validator-set
contract; on Monad it is the staking precompile (docs.monad.xyz) — and **the Stake card goes back to MonadVision after
each stake**. Facts from `notion/chain-pages.json`: no minimum, 15% commission, rewards per proposed block claimed by
hand, a withdrawal 4.5 to 9 hours after unstaking. The row: Step 11, Time 6, the Lede "Eleven steps across MonadVision
and the MetaMask extension…".
**How to write a step from a capture:** say what the screen is, then the one action the ring is on; the Watch is the
one check that prevents a loss on that screen (the address bar, the validator's address, the amount, the unbonding
time) or nothing; never a sentence the capture does not show (Axelar's "the dollar value updates as you type" was
copied into Sui, whose screen has no dollar value).
**Every step carries a Surface and its Link** (the user, 2026-10-05: "are you not adding the surface link on every page", then
"every step has a surface and the surface link"): the Surface is where the reader is ("On wallet.keplr.app", "In the Keplr
extension") and the label is drawn as the Link. A website step links the page its capture shows, and the capture's own file name encodes the address
(`wallet.keplr.app_chains_terra_tab=staking&modal=staking…(Guide-dashboard).png` → `https://wallet.keplr.app/chains/terra?tab=staking&modal=staking…`).
A wallet-extension step links the wallet's site (`https://www.keplr.app/`, `https://slush.app/`, `https://metamask.io/`), as
Axelar, Sui and Espresso did from the start. Terra, Agoric, NEAR and Monad had links on a few steps only; the other 20 were
filled on 2026-10-05 (old values `backups/guide-step-links-before-2026-10-05.json`).

**The guide card's lede wraps with `text-wrap: pretty`** (`scripts/og/guide.html`, 2026-09-29): the Sui card ended on a
line of one word, "at.". It applies to each guide's card the next time that card is made.

**A Watch out opens on the first press, and its note holds an address** (2026-10-14, v355; reported by a teammate on
IOTA: "Gray Background not fills the text", "Watch out at step 5 … not getting opened in the first press"). On a tall
step the note hangs from a 0-height `.enc-gd__hang` beside the capture; a long Body brought the button down past the
row's top, and the row, later in the page, took the press — IOTA 5, Near 6 and 8, Monad 7 and 9 on a desktop. The hang
now sits above the row (`position: relative; z-index: 1`). A note with an address in it ran out of its grey box (IOTA 3
by 69px; step 2 of Agoric, Gravity Bridge, ixo, Lumera, Passage, Sommelier and Terra on a phone): `.enc-gd__note`
breaks anywhere. Pressed through on every note of the 13 converted guides at 1440 and 390 — the press is now
`scripts/guide_press.mjs`, and the conversion run ends with it.

**An address copies on a press** (2026-10-14, v357–v358; the user: "make it such that clicking on the address copies it",
agreed after "first discuss how"). **What can be copied is marked in Notion**: inline code (⌘E) in a step's Body or Watch,
which Super keeps as `<code class="code">` in the card's property; guide.js keeps a property's text as runs (`parts()`)
and draws each code run as a span with the button role (`.enc-gd__copy`, so a long address wraps in its sentence):
the address in JetBrains Mono, the code block's copy mark after it; a press or Enter/Space copies it
(`navigator.clipboard`, else `execCommand("copy")`, else it is selected) and for two seconds the mark is the tick.
**Hover changes the text, never the ground** (v358, the user: "dont change ground color on hover maybe change the tetx
color"): the address and the mark turn green ink `#3F6B27`, the code block's string colour. **The tooltip is the house
one** (the user: "use the same tooltip style we have been using everywhere else") — network.css's "Reward rate": mono
10px uppercase on a black pill, 4px corners — reading "Copy", then "Copied" for the two seconds (the native `title`
went). It hangs above where the address starts, not over the mark: a wrapped address put the mark on its last line and
the tip over its own first line. "Copy" and "Copied" are the copy toggle's `copy` and `copied` lines. A pattern was
rejected: `encapsulate.pool.near` reads like `stake.espresso.network`, and the short forms are not for pasting. Marked
on 2026-10-14, ten places: step 2's Watch of the seven Keplr guides that name a valoper (Agoric, Gravity Bridge, ixo,
Lumera, Passage, Sommelier, Terra), IOTA 3's Watch, NEAR 5's Watch and 8's Body (old text in
`backups/guide-addresses-2026-10-14.json`). Checked on all ten at 1440 and 390, and every guide's text unchanged.

**After changing a guide row's Title or Lede, refresh /guides as well as the guide's own page in Super** (2026-09-29):
the guide's head reads them off /guides, so the page kept the old Lede until the index was refreshed; then make the social
card again (`og_cards.py guides --only /guides/<chain>`), since it prints the Lede.

**Each guide's slide view must show Step, Body, Watch, Surface and Link** — the API cannot switch
a view's properties on, and it is one view per guide. A guide whose slides carry none of them is
left exactly as it was, so the set can be converted one guide at a time.

`guide.js` reads the deck and nothing else: it is **the collection whose cards are not links**
(the other one is "View More Guides"), a row without a `Step` is skipped (the cover slide), the
**longer of the two text properties is the body** and the other is the note — position would break
on a step with no note, and Super's property hashes differ from one guide's database to the next.
A mark is the `data-full-size` on the Networks set's and the Wallet Set's own cards on /guides,
never a guide card, or "Axelar" answers with the guide's cover instead of the chain's glyph.

**The close band carries a way out** (handoff, 2026-09-23): "Need help? Ask on Discord" on its own
line under the two buttons, so it is not weighed against them — its words and its URL are two more
lines of the copy toggle (`help`, `help url`). The **capture frame is 4px on paper with a 1px ink
border** — the selected-state hairline, because on this page the capture is the one thing to look
at; it was 12px on ink with a `#D9D9D2` ring until that pass.

**A step is the design's own boxes** (re-read 2026-09-25, v293): a header (count and surface |
title, body, and on a wide step the note), then the capture 24px under it — or, tall, a row of
the capture and the note beside it. It had been one grid whose note row was `1fr`; in a
one-screen band that row took the spare height and the capture sank to the bottom (334px down at
1440×900 against 196). Tall or wide is guessed from the surface ("extension") at build and settled
by the capture on load. The headings carry `!important` (minima had the head at Outfit 800 48px and
the step and close titles at 500 35.2px), the numeral is the file's own formula (488px at
1440×900), and the ground is `background-attachment: fixed` — the file's single sticky ground. **That ground is a line grid**
(the handoff of 2026-10-22, the user: "change the dot grid to line grid"): 32px lines at 5% ink on the paper, and at
5% paper on the ink head and close (the head had no ground before, the close had paper dots), a line through the
screen's centre each way (`calc(50% + 16px)`); it was a 22px dot grid. It went in at 64px and 7% (v375), the cover of
/brand with it; the same afternoon the handoff drew the guide's tighter (the user: "made the grid more tighter", v376)
and took away the paper box behind the step's body (`.enc-gd__well`), which cut a blank rectangle into the lines — then
put it back (v377): solid paper behind the body paragraph only, 4px corners and a 6px paper spread, the title and Watch
out on the lines. /brand's handoff kept 64px at 7%.
**The frame follows the capture**: a wallet shot is tall (360:788) and stands beside the note; a
dashboard shot is wide (16:9) and runs under the header. `guide.js` reads the file's own
proportions on load and sets `[data-enc-shot]`. The band is one grid, so opening a note never
squeezes the capture. Sizes and how the captures are taken: `notion/guide-screenshots.md`.

**Axelar was nine steps, not eight** (2026-09-22: the handoff wrote eight; its slides numbered nine, so "Check us
before you pick" was split into *Find us in the list* and *Check our numbers*). **Today it is seven** (read 2026-10-08):
the team rebuilt it on the Keplr Dashboard with a capture for every step — 01 Open Keplr's Axelar staking dashboard …
07 Check it worked. The row's `Step` is what the picker and the head count, so it follows the slides.

**Three traps paid for.** The deck was found by "the cards that are not links" until `Link` was
switched on — Super renders a card with a url property as an anchor, so both collections became
links and the page fell back to raw Notion; it is found by **numbered titles** now. The body and
the note were told apart by length, which swapped them on every step whose note was the longer
line; they are read **in the view's order** (Body, then Watch — Super drops an empty property, so
a step with no note simply has one text), and a text repeating the step's title is skipped, which
is a `Title` property left on beside `Name` (the slide database had one; it was deleted). And the
build has to claim the page
(`[data-enc-guide]`) **before** the index fetch — the observer fires again while it is in flight
and two builds appended two sets of bands.

**Every band is a stop of the site's snap** (`snap.js` since 2026-10-28, `docs/main-css.md`, "Snapping"): one gesture
or key, one band, and from the last the page goes on to the footer's top; off under 701px and with reduced motion. It
was the design's `scroll-snap-type: y mandatory` with `snap-stop: always` on `html` until then, Chrome's own snap, a
screen in under 200ms: the hardest on the site, and it pinned any scripted scroll. **A step rests at the top** since v348 (the user's
screenshot, 2026-10-02): Super's `html { scroll-padding-top: 62px }` had stood every key and trackpad snap 62px
down with the band before it showing above — the chain pages' fault of v339, and older than the old page CSS
(checked with it put back). guide.css sets it to 0 on a built guide; it still matters for every link to a step.

**The page opened at its foot** until 2026-09-23: ten screens are inserted above the reader on
build, and Chrome's scroll anchoring answered by holding what they were looking at — the footer —
in place. `overflow-anchor: none` for the page, and guide.js restores the top when the build
started there (a `#block-…` link is left alone).
**And it still opened at its foot and climbed** until v340 (the user, 2026-09-30: "why does every reload start
at the bottom and scroll up"): the snap was keyed on the build, so the footer — the raw page's one snap stop — was
the snapped target when the bands went in above it, a mandatory snap re-aligned the page to it (not anchoring:
that was already off), and the restore to the top ran as a 1.5s smooth scroll under the page's own
`scroll-behavior`. Now guide.js switches the snap on (`html[data-enc-guide-snap]`, which snap.js reads the bands
under, guide.css until 2026-10-28) only 120ms after the built page stands at its top, and the restore is `behavior: "instant"`. Reproduced
and proved with a reload in headless Chrome, sampling scrollY every 60ms (`scratchpad/guide-handoff/steps-reload.mjs`):
0 → 8038 → a 1.5s climb before; 0 throughout after. Headless wheel gestures did not move this page under the CSS snap
(each synthetic event was snapped back); with snap.js they do, and a reload stays at 0 (2026-10-28).

## A guide links its chain page (handoff 2026-09-30, v338)

**A guide carries no questions-and-answers band, and the chain page's questions are not copied onto it** (the user,
2026-09-29, "yes" to: they live once per chain on the chain page, with the FAQ data; two copies drift and engines pick
one). The link to the chain page below stands in for it.

The close band's last line is **the side routes**, as *Staking Guide Variation 1d* draws them: two tertiaries on ink
(Hanken 15/500, a 20px green badge that slides 3px on hover) 28px apart, 4px under the two buttons — **"Axelar's terms
and common questions" → /networks/axelar#terms**, then "Need help? Ask on Discord". The glyph carries the verb: a right
arrow stays on the site, the up-right arrow leaves it (`badge("go")` / `badge("arrow")` in guide.js). Nothing is typed:
the label is the copy toggle's new `terms · {chain}’s terms and common questions` line (fallback in `CONTENT`), and the
target is the Networks set card on /guides that carries the chain's name — a mainnet row is a page and its card links
to it (`marks()` keeps `__pages`), a testnet-only chain has no page and so no link, as the file says. chain.js gives
every band its key as an `id` (`terms`, `estimate`, and since 2026-10-23 a row page's section by its title, `what-we-run`, `common-questions`, in place of `s0`, `s1`; `validators`) and **holds the `#terms` landing** (`landHash()`): the bands
do not exist when the browser tries the jump, and React's adoption puts the scroll back at the top, so the landing is
retried over three seconds until a wheel, touch or key from the reader (v339: a check on scrollY had taken Super's
router's own scroll, 300ms after the first landing, for the reader and stopped half a screen short — the user's
screenshot). **The bands start at the top** (v339): Super's `html { scroll-padding-top: 62px }` had rested every
snap and every anchor jump 62px into the band; chain.css sets it to 0 on the chain page. Measured with the design rendered
beside the live page (`scratchpad/guide-handoff/`): the row's boxes match to the pixel at 1440 and 1920, and it stacks
at 390.
**The right margin (the user, 2026-09-30):** above 1728 the step's content had been centred at 1568px (the audit of
2026-09-26), so at 1920 the words ended 176px from the band's edge where the file has 80. The rule is gone; the words
sit at the edge at every width, as the file draws them. **Where the close band's words live** (the user asked): every
line of it is the "Guide page copy" toggle on /guides (`3e3e800a…a576f9`) — Done, Staked with Encapsulate., the close
line, Next, All guides, terms, help — read by guide.js from the index it already fetches; the step words are the
guide's own slide database and the Title and Lede the Guides Database row.

## The guides picker (/guides, guides.css + guides.js, 2026-09-16)

Design *Guides Set* 6d "One question at a time": the band asks "I want to stake &lt;chain&gt; with
&lt;wallet&gt;." and finishes the sentence as the reader picks. It reads three galleries Super already
renders on the page — the Guides Database, the **Networks set** and the **Wallet Set** — and writes
no copy of its own.

**A linked view is not the database.** Add a linked view of a database to a page and Super renders it
under the *view's* own block id; the source database's id is nowhere in the page, and the source
block can still exist as a plain page link with no rows in it. A view can also be a **table** rather
than a gallery. So `guides.js` finds its two sources by content: of every `.notion-collection` other
than the guides one, the chains are whichever overlaps most with the guide rows' own names, the other
is the wallets; items are gallery cards **or** `tbody tr`, both carrying the title and the glyph. It
marks what it used with `data-enc-source`, which is how the CSS hides them (ids alone did not).

**The Guides gallery view must show Networks set, Wallet Set, Step and Time** — the picker reads the
wallet, the step count and the minutes off the rendered card. They are hidden on the card by CSS.
Notion's API cannot switch view properties on; that is a manual step.

**The picker is its own screen** (design *Guides Picker*, 2026-09-16; *Guides Set* re-read
2026-09-26): the band is at least one viewport tall on the #F2F2ED ground, padded `64px
clamp(28px,7vw,110px) 64px` (88px on top under 500, where the bar is two lines), with a bar across
its top carrying the crumb and a counter — both Notion texts (the last two paragraphs in the callout);
only the counter's two numbers are rewritten by the script: **the chains are the mainnets /networks counts**
(`window.encCounts().mainnet`, the Networks set's rows; the picker's own 28 until it answers) and **the guides are the
gallery's cards**, which its view keeps to the Live rows (2026-10-14, the user: "shouldn't the chain count be = what we
display in network … guide count should be equal to whatever we have live"; it had read "13 chains · 13 guides", the
chains that had a guide, and counted guides one per chain). It is a lone band of the
site's snap (`snap.js` since 2026-10-28; a second IIFE in guides.js until then): a gesture heading at the panel from
within half a screen lands on it, one gesture leaves it whole. Once a pick grows it past the screen it is no stop, so
keepInView's scroll stands (measured 2026-10-28: 1366×768 scrolls 65px and stays, 1024×768 110px).

**Once a chain is picked the band grows past the screen** (the wallet row and the 357px card join
the sentence: 1,021px at 1440×900 with the old padding). The handoff of 2026-09-26: 64px top padding
instead of up to 200, and on a pick, if the card's foot is below the fold, guides.js `keepInView()`
scrolls by just that difference (24px of air; never scrollIntoView, never when it fits). The snap
does not undo it: the grown band is no stop. Measured with real clicks: 1440×900
and 1920×1080 fit without a scroll, 1366×768 and 1024×768 scroll 65 and 110px, 390×844 280px; the
card's foot at 24px above the screen's edge each time.

**Centre marks the design's way.** Every glyph is `left/top: 50%` + `translate(-50%, -50%)` at 116%
of its disc, so the overflow is clipped evenly. Centred as a grid item instead, the overflow fell to
one side and every mark sat 2.6px low (the user spotted it). Chain disc 24px, answer-card wallet
badge 38px around a 30px mark, answer field 520×272 (1.91:1, the blog covers' ratio).

**Step and Time came from the guides themselves** (2026-09-16): each guide's final slide, taken in
**gallery order** — not filename order — and the step badge read off the rendered image. Largest is
18 steps → 9 minutes, every other Time proportional. Guides for chains that are not in the Networks
set are `Network = Rough` (Stargaze, UX, Quicksilver, OmniFlix, Namada, Juno), which drops them from
the Mainnet view; MELLOW stays Mainnet and so is not reachable from the picker until Mellow is a row
in the Networks set.
