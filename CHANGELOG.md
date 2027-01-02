# Bitcoin FilmFest — changelog

Short, human-readable record of public website changes. One dated entry is required for every source change that affects the website.

## 2027-01-01 — Venue block with map and logo, film submissions open, one contact e-mail

- `/27/`: Kinoteka logo, smaller address, full-width map in site colours.
- Film submissions shown as open on a rolling basis (form or e-mail) on `/27/`, the press FAQ and `llms.txt`.
- Public contact address is hello@bitcoinfilmfest.com.

## 2027-01-01 — Audit fixes: venue and hotel on /27/, footer links, feed, dead links, speed

- `/27/`: venue address with an OpenStreetMap map and Google Maps link, recommended hotel (Mercure Warszawa Centrum), a short code of conduct and press material links.
- eXch removed from partners, `/partners/`, `/24/` and the thank-you page.
- Dead links replaced, archived or unlinked (The Crypto Radio domain is for sale). Closed restaurant Różana removed from `/26/`.
- Footer: Press, Press kit, Partners, Become a Friend, Gallery, Trailers, Contact.
- `/feed.xml` now lists the Reel and is linked from the page head. `llms.txt` updated.
- Builder notes and outdated copy removed from `/23/`, `/25/`, `/about/`, `/press-and-media/` and `/sitemap/`.
- `/thanks/` is noindex and out of the XML sitemap.
- Speed: trailer player loads on click; smaller film hero backgrounds; WebP or JPEG copies of the heaviest artwork; 640px gallery copies.

## 2027-01-01 — Film page: THE BITCOIN FARMER

- New film page for the Cointelegraph documentary screened at BFF 2023.

## 2027-01-01 — Bitcoin Video Magazine: all issues linked

- Added Issue #2.5 and linked every issue title to its YouTube upload.

## 2027-01-01 — Article: Bitcoin cinema in 2026

- New article `/reel/bitcoin-cinema-2026/`: the year in Bitcoin films, with film-industry numbers from Stephen Follows and Stat Significant, two charts and its own share card.

## 2027-01-01 — Thank-you page section backgrounds

- `/sponsors/thank-you/`: section surfaces from the site palette, rabbit in the blue hero, partner logos on a full dark section, perforation dots removed.

## 2027-01-01 — Thank-you page for past partners and sponsors

- New unlisted page `/sponsors/thank-you/` (noindex, not in the sitemap): four editions, 2026 highlights, partner wall.

## 2027-01-01 — Bitcoin Video Magazine: Issue #3

- Added Issue #3 (Beans & Rice) with its YouTube link, chapters and source to the film page.

## 2026-12-31 — The New Radical stills

- Added three stills from the film, used with permission.

## 2026-12-31 — Page share cards

- Own 1200x630 link-preview card with the white logo for 15 pages (cinema, films, festivals, awards, join, filmmakers, companies, reel, press and media, press kit, gallery, credits, site map, thanks, BFF’24).
- BFF’24 no longer uses its 8 MB poster as the preview.

## 2026-12-30 — Dead external links

- 22 dead links now point to an archived copy (web.archive.org), including the BFF’25 “Beyond the Frame” press release and several credit links.
- Trezor Academy and the CBC “Searching for Satoshi” page point to their new live addresses; a misspelled Kinoteka address is fixed.
- 9 links with no usable copy (deleted videos, a deleted post, closed pages) were removed; the text stays.

## 2026-12-30 — Small copies for newer film artwork

- Film stills were skipped by the last resize (a script bug). They and other large newer artwork now ship smaller copies. Originals and layout are unchanged.
- `scripts/make_responsive_images.py` now remakes a small copy when its original has been replaced under the same file name.

## 2026-12-30 — Film frames on two film pages

- `/cinema/films/bitcoin-season/` and `/cinema/films/bigger-than-bitcoin/` now show four frames each, taken from the films on YouTube, with credit and a link to the source.

## 2026-12-30 — Reel: one date per day

- News from the same day now sits under one date in the Chronicle. Each note keeps its own “Read more” link.

## 2026-12-30 — Partners page, patrons on edition pages, donations and the Artist Pass form

- New `/partners/` page: every sponsor, media partner, community and venue from BFF’23 to BFF’26 on one wall, with a link to the friends of each edition. `/sponsors/` forwards to it, and `/sponsor/` (Become a Friend) links to it.
- BFF’23, BFF’24 and BFF’25 show their patrons and friends as logos, all from one file, `_data/partners.yml`.
- `/join/` (Contribute) has a “Patrons of Culture” carousel and a Donate button: a Lightning invoice by QR code, plus an on-chain address. The dialog is in `assets/js/support.js`; nothing is stored on the site.
- The Artist Pass on `/27/` opens its application form instead of an e-mail.

## 2026-12-29 — Reel: corrected dates and links

- Corrected 34 Chronicle entries: dates now show the day of the event or article, dead and homepage links point to a page that carries the story, and a few headlines match their source. This includes 13 corrections prepared on 5 December that had not reached the site.
- Removed one duplicate notice about BFF’26. The Chronicle now has 150 entries.

## 2026-12-29 — Pre-Release Pass extended by one week

- The Pre-Release Pass is now on sale until 7 January 2027 (was 31 December 2026) on `/27/` and in the BFF’26 press FAQ, English and Polish. Price (55,555 sats) and the 100-ticket cap are unchanged.

## 2026-12-29 — Profiles for Unknown Certainty and JD

- Added a company page for Unknown Certainty, partner of BFF’25 and sponsor of The PoWies, and a profile for its founder JD, a PoWies 2025 judge. Site map counts updated: 274 generated routes, 234 public.

## 2026-12-28 — Add the trailers page

- New page `/cinema/trailers/`: 70 Bitcoin film trailers and teasers from the Bitcoin FilmFest YouTube playlist, with a player, a thumbnail grid and links to film pages. The Cinema page links to it.
- Trailer players on film pages, series pages and the trailers page now fill the whole cinema screen width.

## 2026-12-28 — Add the Roxom company profile

- Added Roxom to the Cinema company directory, with a link to its official 2026 recap.

## 2026-12-28 — Always-free BFF’27 passes and The New Radical

- Distinguished the always-free Artist Pass and Volunteer Pass from the paid Pre-Release Pass, with separate artwork and contact links.
- Expanded The New Radical with festival, release and reception notes, updated viewing links and a trailer that spans the visible cinema screen.

## 2026-12-24 — Restore the films page and PoWies styling

- Closed two CSS blocks in `cinema-frame.css` that lost their closing brace in the #151 and #106 merges. Browsers ignored every style after the first one, which broke the header and list on `/cinema/films/` and the whole look of `/powies/`.
- Removed the `.cinema-row-thumb[srcset]` rule added with #106. It never took effect because of the missing brace, and it would have made the `/cinema/` list thumbnails far too large.

## 2026-12-24 — Lighter archive and cinema artwork

- The BFF’23 and BFF’25 photo albums, the BFF’25 page photos, the Cinema hub film rows and the film-page posters and stills now ship smaller copies next to each original and let the browser pick the size it needs. Originals, URLs and layout are unchanged.
- Added `scripts/make_responsive_images.py`, which makes the copies and writes `site/_data/responsive_images.yml`. Run it again after adding large artwork.

## 2026-12-24 — BFF’27 programme ideas

- The BFF’27 page adds a "Programme ideas" section: Revolution.Rocks, Pitch Stage, Art Hall, Film & Bitcoin workshops and a Community Stage, all marked as proposals with dates and details subject to confirmation.

## 2026-12-24 — Hummingbird: more official videos

- The Hummingbird page links the official trailer, sizzle reel and teaser hosted on the film’s own website, under the YouTube trailer.

## 2026-12-23 — New posters for five more films

- New Bitcoin FilmFest poster artwork for *One Attempt Remaining*, *Parallel Space*, *The Bigger Bubble*, *What the F\*ck Is My Password?!* and *Who Is Bitcoin?*, each in its own style. The poster-wall header was rebuilt.

## 2026-12-23 — GOD BLESS BITCOIN film page: official poster, stills and full credits

- The page now uses the vertical poster directly from the filmmakers' press kit (artwork by Eduardo Vilela) and six official interview stills, the first as the hero backdrop. Stills and poster come from the filmmakers' own download pack, which they offer for use on other platforms; each carries a credit and a source link.
- Fuller credits from the film's own team page and poster, the 38 featured participants listed by the filmmakers, a link to the New Roots Films company page, and the IMDb reference.
- Runtime corrected from 80 to 89 minutes for the official YouTube cut (New Roots Films lists 80). The new Watch button opens the official free viewing page, with direct links to both GodBlessBitcoin.com and YouTube in Where to watch, and the page links the extended LAYER 2 edition and the filmmakers' free screening permission.
- The Bitcoin 2024 listing used as a source no longer exists, so the premiere line now cites the filmmakers' July 2024 press release.
- Film pages: the trailer now fits inside the visible screen instead of running under the black side bars, and is never taller than the window. The hero shows a clock before the runtime and a flag before each country (a small flags-only font, Twemoji, CC BY 4.0, makes flags show on Windows too). A film can carry a large "Watch" button (new `watch_url` and `watch_label` fields) that opens the film; GOD BLESS BITCOIN has it. Names that have a filmmaker profile now link to it in the cast and credits.
- Added filmmaker profiles for Michal Siewierski (director), Brian Estes and Kelly Estes (writers and lead executive producers), without portraits yet.

## 2026-12-22 — New posters for twelve films

- New Bitcoin FilmFest poster artwork, each in its own style based on the film's real footage and the filmmakers' graphics, for *Anatomy of Bitcoin*, *BitChamler*, *Bitcoin Rising*, *Bitcoin Castle*, *Block 170*, *Build on Bitcoin: The Bulgarian Journey*, *Comeback Country*, *Follow the Money*, *Free at Sea*, *Immutable History* and *Network Effect*. *Bigger Than Bitcoin* now shows its official poster from My First Bitcoin. The poster-wall header and its social preview were rebuilt from the current posters.

## 2026-12-22 — Films database: lighter, clearer list

- `/cinema/films/` shares its own header art as the social preview image. Site-wide, a page with header art (`hero_image` or `header_image`, for example the Kinoteka and Kino Amondo company pages) now uses it as its social preview when it has no poster or explicit `image`; film pages keep their poster.
- List posters are 20% smaller, titles are larger, and every film has a two-sentence description under its title.
- The list loads small WebP copies of the posters (about 0.6 MB, 1.3 MB on high-density screens, instead of about 33 MB). Run `python scripts/build_film_thumbs.py` after changing a poster.

## 2026-12-22 — Softer film flicker

- The projector-style brightness flicker behind every page is 60% weaker and 20% slower. It was distracting, most of all next to highlighted text, which stays still while the page around it pulses. The film grain, scratches and dust are unchanged.

## 2026-12-22 — Correct The Crypto Castle profile

- Replaced unrelated documentary claims and a placeholder trailer with verified details and public sources for Viv Ford's comedy series.

## 2026-12-22 — Films database redesign and a poster for every film

- `/cinema/films/` opens with a full-width header image like the film pages, then a full-width table: poster, title and director, year, length, country and type. Posters are much larger, the year has its own column, and the status tags are gone. Films in development or production move to their own section below, "Films we are waiting for", on a dark navy band.
- Every film now has a poster. 24 film pages that showed a plain title card, a still or nothing get the film's official poster or key art, credited to the rights holder with a source link. 17 films with no official poster yet (including every in-development title) get poster artwork made by Bitcoin FilmFest, credited as such. Wide key art gets a portrait list version so it is not cropped in the table.
- Filled missing runtimes and countries from primary sources (festival listings, distributor pages, the films' own uploads) for 12 films. Corrected two values against primary sources: *This Machine Greens* runs 38 minutes (102 was the length of the premiere livestream), and *Banking on Africa* is a United Kingdom production (IMDb, Documinute Films Ltd).
- Six films that showed a wide video still as their poster now show their official portrait poster (IMDb primary image): *Banking on Bitcoin*, *Finding Satoshi*, *God Bless Bitcoin*, *Life on Bitcoin*, *Money Electric* and *The 1Up Fever*. The header of `/cinema/films/` is a wall of the films' own posters.

## 2026-12-20 — PoWies archive: silver awards theme

- `/powies/` now uses the silver PoWies design: brushed silver hero, Olivers Barney (PoWies Display) wordmark and headings, graphite sections, silver medallions, grayscale judge portraits and sponsor logos, the POW! key art in the mission section and a restrained mint accent. The archive facts, winners, categories, judges, sponsors, 2025 terms and dates are unchanged; the page stays a public archive with no submission form, countdown or entry UI.
- Replaces the paper-screen layout of the PoWies archive with the silver design while keeping the shared Bitcoin FilmFest navigation, seats and footer. No routes were added or removed.

## 2026-12-18 — PoWies 2025 archive page

- Added `/powies/`, a static archive of the first PoWies Bitcoin advertising awards at BFF’25: the original artwork and statuette, categories and prizes, winners (Mempool took Grand Prix and Visual; StreetCyber took Identity), judges, sponsors and the 2025 terms and conditions. The competition is marked closed; there is no entry form, account or backend.
- Linked the archive from the BFF’25 PoWies section and the festivals list. Updated the route inventory: 269 generated routes, 229 public/indexable, 22 shared/core pages.

## 2026-12-18 — Email-first BFF’27 checkout

- The ticket checkout now asks for the e-mail first (button “Get your pass”, “Step 1 of 2”), saves it, and only then shows quantity, npub and “Get Lightning invoice”. Saving an e-mail does not hold a pass, send reminders or add anyone to the mailing list. The first screen says “We e-mail your ticket after payment.” and links “Terms, refunds and privacy”; the ticket terms page explains what is saved and for how long. The discount-code box is hidden for now.

## 2026-12-17 — Four new Cinema organization and venue profiles

- Added Filmweb, ARTE, Kinoteka and Kino Amondo to `/cinema/companies/`, with public sources for their festival connections. Cinema profiles now identify their subject in structured data, with cinema venues marked as movie theaters. Refreshed the route inventory from the production build. Kinoteka now has a full-width header photo of its columned entrance in the Palace of Culture and Science (Basia Łabaj, CC BY-SA 4.0, credited on the page), Kino Amondo has a header photo of its night-time neon front (from the venue's own website, credited on the page), and Kinoteka adds a photo of its red screening-room seats (Panek, CC BY 3.0). ARTE shows its wordmark. Company pages can now carry an optional header photo with a credit line.

## 2026-12-17 — Press pages: black side bars

- The BFF'26 press pages (`/26/press/`, all articles, FAQ and infobase, EN and PL) now keep the black cinema bars on the left and right window edges, like the rest of the site. Before, the blurred header photo showed through at the edges.

## 2026-12-17 — Film pages: black side bars back, poster only

- The black cinema bars on the left and right stay on film pages with artwork, like on every other page. The hero image runs underneath them.
- Under the poster in the hero there is no caption or "Poster source" link any more, and the poster is larger. The poster credit and source link moved to the facts list lower on the page.

## 2026-12-17 — Filmmaker share cards: new look for all 40 profiles

- New link-preview cards (dark sea blue, cut-out portrait, strip of the filmmaker's own scenes) for all 40 filmmaker profiles, including John McManus and Terence Michael. The files are new names (`<slug>-t3.jpg`) so Telegram and X fetch them fresh.

## 2026-12-17 — John McManus and Terence Michael filmmaker profiles

- Add filmmaker profiles and credited portraits for the STRANGE CURRENCIES collaborators.

## 2026-12-17 — Film pages: hero reaches both window edges

- The black room frame no longer covers the left and right edges of film pages with artwork, so the hero image now runs to the window edges.

## 2026-12-17 — Film pages: full-width hero

- Film pages with a poster or stills now open with the artwork running edge to edge, straight under the menu, with no paper frame or sprocket holes on the sides.
- A white lowercase "← all films" link sits on the image. A soft dark fade along the top keeps it and the menu readable on bright artwork.
- The film title is larger and has a shadow; poster and text sit further in from the left edge on a deep fade instead of a dark box.
- The active menu item is now plain white instead of blue, site-wide.
- Film pages without artwork keep the old layout and back link.

## 2026-12-17 — $BLEEP: Season 1 player, research and artwork

- The `$BLEEP` page is rewritten from primary sources: a retro sci-fi animated series by Fzero (Ninefold), Season 1 released on Rumble and Nostr from May to September 2026, screened at Bitfest Manchester, with the Season 2 world premiere announced for BFF'27. The old placeholder text about an "anthology TV series" is gone.
- New "Watch here: Season 1" block: all 11 transmissions play in one full-screen-width player, with a filmstrip switcher, previous/next buttons and a Rumble link. Any series page can use it through an `episodes:` list in its front matter (`_includes/film-episodes.html`, `assets/js/episode-player.js`). Without JavaScript every card links to the episode on Rumble.
- Official key art replaces the generated title card; eight stills from the episodes, the Season 2 artwork and episode cards added.

## 2026-12-17 — Signup form records which page it was used on

- The footer newsletter form now sends the path of the page it was submitted from (for example `/27/`) together with the e-mail. The signup service stores only that path, so the festival can see which pages bring in subscribers. No change to what visitors see.

## 2026-12-17 — Laissez Faire PL company page, with a logo

- New community page `/cinema/companies/laissez-faire-pl/`: the Warsaw libertarian play-tank behind the Laissez Faire podcast (228 episodes, including the Bitcoin series Bujać! and Yellow Pill), the Laissez Fest meetups and the Laissez Faire United football team.
- Company pages can now show an optional logo beside the title (`logo` and `logo_alt` in the page's front matter). Laissez Faire PL is the first to use it, with its own wordmark.

## 2026-12-16 — Parallel Space: teaser embed from the Bitcoin FilmFest YouTube channel

- The film page now plays the longer 2024 teaser (about 5 minutes) from the festival's own YouTube channel. The shorter 2026 CinePunkt teaser on Vimeo stays linked under official links.

## 2026-12-16 — Filmmaker profiles, batch 4

- Eleven new filmmaker profile pages under `/cinema/people/`: Antonio Toni Andrić and Bratislav Braca Vasilić (BitChamler), Cullen Hoback (Money Electric: The Bitcoin Mystery), Emil T. Jonsson (The Man Who Wouldn't Cry), Graham Rittener (Dare to Dream: A Story From El Salvador), Aubrey Strobel (Lekker Feeling), Pedro (Anatomy of Bitcoin), Uncle Chris, SatoshiSound and Jake Witzky (Bitcoin and Friends), and Graham Elwood, whose announced documentary Bitcoin Saves El Salvador has not been released yet.
- Six profiles have a credited portrait from a public page (own site, channel or company, festival or conference page). The other five have none, because no clear public photo was found or the person works under a pseudonym.
- Each new profile has its own share card, and all but Graham Elwood have a "Scenes from their films" section.
- Bitcoin and Friends film page: producer shown as SatoshiSound (Robert Allen).

## 2026-12-16 — Filmmaker profiles: posters, scenes and photos

- Each profile now shows its films as poster cards (poster, title, year and the person's role) instead of small thumbnail rows.
- New "Scenes from their films" section on all 27 profiles: four stills from the person's own official trailers or films, each linked to its film page and source video.
- New "Photos" section on 12 profiles with credited photos from Bitcoin FilmFest's own posts, the filmmakers' own sites, event or speaker pages and podcast pages.
- Naeem Mahmood now has a portrait, from his own website.

## 2026-12-16 — Golden Rabbits page: what the awards are, winners with links

- `/awards/` now explains what the Golden Rabbits are (the meaning of the name, the statuette, the four categories, jury and audience vote) before the winners, and links each winner to its film page, to the filmmaker's profile where one exists, and to the edition page (`/23/` to `/26/`).
- New at-a-glance table of all winners by edition and category (it stacks on phones), a list of winning filmmakers who have a profile with what they won, and two short stories from BFF’26 (Bruno Schiebel, Redy).
- Winners data (`_data/golden_rabbits.yml`) now carries the filmmakers as linked people and film pages for all winners (BFF’24 Searching for Satoshi and My Trust in You Is Broken were not linked before). Spelling follows the film pages: Arthur Machado, Halana Mediavilla, Bitcoin Shooter.

## 2026-12-16 — BFF’27 checkout: payment-by-hand details shown when checkout fails

- When the ticket checkout does not load or an order fails on `/27/`, the “Pay by hand” box now opens by itself and the message names the Lightning address (bitcoinfilmfest@getalby.com), points to the on-chain address in the box, and asks the visitor to e-mail hello@bitcoinfilmfest.com with the time of payment and the address for the ticket. Before, the box stayed collapsed until clicked.

## 2026-12-16 — BFF’27 checkout: no more endless "Checking checkout…"

- The ticket buttons on `/27/` no longer wait for ever when the ticket server does not answer (blocked domain, VPN, ad blocker, slow connection). The checkout status request has a 10-second limit and one automatic retry; if it still fails the button says "Checkout not loading · Retry" and the ticket section explains what to try and gives hello@bitcoinfilmfest.com.
- Ordering has a 25-second limit with the existing "Checkout is having trouble" message.
- New "Pay by hand" box in the ticket section of `/27/`: a Lightning address (bitcoinfilmfest@getalby.com) and an on-chain Bitcoin address for visitors whose checkout does not load or who have a slow connection. They pay, e-mail us, and we send the ticket by hand. The checkout failure message points to it.
- Anonymous GoatCounter events count checkout outcomes (`bff27-checkout/types-ok`, `types-fail-timeout`, `types-fail-network`, `order-created`, `order-fail-*`), with no personal data, so a stuck visitor shows up as a number.

## 2026-12-15 — Film page corrections from the filmmaker research

- Searching for Satoshi: IMDb link now points to the right title (tt31459884) and the runtime is 44 minutes (the CBC broadcast).
- Menger. Notes on the Margin: removed a personal e-mail address from the page; the BFF’24 programme now spells the director Tomasz Agencki and calls the screening the English-language premiere (the Polish premiere was in December 2023).
- The Gimp and the Hitman: BFF’26 status now reads "selection, online (VOD) after the festival", as in the BFF’26 recap.
- Dirty Coin: the director is credited as Halana Mediavilla, her own spelling.
- Bitcoiners: links to the former official site (now a parked domain) point to an archived copy.
- Hummingbird: The Bitcoin Jungle Story: director credited as Matt Hornick (DirectorHodl); the trailer field now holds the official trailer.
- The Satoshi Mystery: removed a trailer link that is now a private video.

## 2026-12-15 — Studio and community profiles (Bitcoin-aligned only)

- Seven new company pages under `/cinema/companies/`: MandelDuck Studios (Christian and Mayu Moss, Planet Bitcoin), Murdawk Media (web, video and live production studio, Bitcoin++ conferences), 21C Studios (Bitcoin-only video agency), 21 Bitcoin Polska (the Polish Bitcoin-only community, TwentyOne network), My First Bitcoin (Bitcoin education nonprofit), Simple Proof (Bitcoin timestamping, Immutable Democracy and Immutable History) and What Bitcoin Did (Bitcoin podcast and documentaries, Follow the Money).
- New filmmaker profile: Brad Mills (producer of This Machine Greens, Magic Internet Money podcast, BFF'26 jury member).
- Bigger Than Bitcoin, Immutable Democracy, Immutable History and Follow the Money now link to their company page.
- Film pages now show a production company's name instead of its internal slug in the details list.
- Only studios whose work is Bitcoin-native were added. Large broadcasters and streamers credited on films were left out on purpose.


## 2026-12-15 — Filmmaker profiles, batch 3

- Seventeen new filmmaker profile pages under `/cinema/people/`: Tomer Kantor (Bond to Unbind), Aaron Mucke (Human B), Rémi Forte (The Satoshi Mystery), Luke Willms (Unbankable), Tomasz Agencki (Menger. Notes on the Margin), Dimitri Raft (The Gimp and the Hitman), Lauren Sieckmann (Unbanked), Naeem Mahmood (Gods of Their Own Religion), Paul Kemp (Searching for Satoshi), Matt Hornick (Hummingbird: The Bitcoin Jungle Story), Tucker Tooley (Finding Satoshi), Carlos "Pocho" Villaverde (Hotel Bitcoin), Martin Piga (Parallel Space), Jenna Reid (Network Effect), Bruno Schiebel (Bitcoin Castle), Alexander Heil (Lekker Feeling) and Redy (The Maxis Club Show).
- Twelve profiles have a credited portrait from a public page. Naeem Mahmood, Matt Hornick, Tucker Tooley, Carlos "Pocho" Villaverde and Redy have none, because no clear public photo of their face was found.
- Each new profile has its own share card (name, films and a strip of scenes from the person's own trailers or films).
- Finding Satoshi: directors corrected to Matthew Miele and Tucker Tooley (it wrongly named Alex Winter), producers and production companies added, release date corrected to April 22, 2026.

## 2026-12-15 — BFF’27 ticket section: Pre-Release Pass price deadline next to the price

- The Pre-Release Pass ticket on `/27/#tickets` now says "Pre-Release Pass price: until 31 December 2026" directly under the 55,555 sats price, in addition to the existing lines in the section intro and the pass note.

## 2026-12-14 — Home page rebuilt: tickets, join buttons, full-width testimonials; new Festivals page

- The home page no longer lists festivals. The hero has one featured card, a big "BFF’27" with "Get your tickets" (Pre-Release Pass, goes to the ticket section of `/27/`), and three icon buttons: Filmmakers zone (the public "Artists' submissions" Google Form, set in `site/_config.yml` as `join_filmmakers_url`), Contribute, and Stay on set (scrolls to the newsletter form in the footer). Buttons have thicker borders and turn amber on hover.
- The line above the title now reads "Worldwide since 2022 · block 763,500" (the first block mined on 17 November 2022, UTC). The title is set on two lines ("the heart of" / "bitcoin cinema") in a wider column.
- Mr. Rabbit is about twice as large and uses the high-resolution brand art (`legacy-home/mr-rabbit-hd.webp`, from the press-kit rabbit) instead of a 193 px picture stretched to 370 px. The BFF logo on the left of the blue screen is visible again: the background art is sized to the first screen instead of the whole page.
- Guest testimonials moved out of the blue screen into their own full-width cream screen (at least half the window tall) between "Stories no one else is telling" and the footer, with faint festival photos across the whole width (`assets/images/home/testimonials-strip.jpg`).
- The cinema seats at the bottom of every page are 20 % larger. On the home page the current-page label in the top bar is a house icon instead of the word "home".
- New `/festivals/` page with the full list: BFF’27 down to BFF’23, Minis and roadshows, Golden Rabbits. It is the first entry in the Festivals menu.
- Fix: links to a fragment, such as `/27/#tickets` or an on-page link, did not scroll the page (the soft-navigation script re-fetched the page and jumped back to the top). They scroll to the target now.
- Route inventory updated: 225 generated pages, 185 public.

## 2026-12-14 — Telegram invite links removed from BFF’26 and press pages

- The BFF’26 page FAQ no longer links to the BFF’26 or Community Telegram groups: ticket transfers go through a Nostr DM or a tag on X, and "How do I reach you?" lists e-mail, X, Nostr and LinkedIn.
- The 2026 press pages (English and Polish), the press info-base and `/presskit/` drop their Telegram contact links. The Telegram group is invite-only and its links are no longer published.

## 2026-12-14 — Telegram is invite-only: no public link in the footer

- The Telegram icon in the shared footer no longer links to the group. Clicking it opens a small popup: the chat is invite-only, DM us (Nostr, X, Instagram) or e-mail info@bitcoinfilmfest.com for an invite.
- The Telegram address is removed from the site settings and from the organisation's `sameAs` list in the page metadata.

## 2026-12-14 — Filmmaker profiles: own share cards

- Each of the ten filmmaker profiles under `/cinema/people/` now has its own link-preview image (`assets/images/social/people/`), instead of the generic BFF'27 card: the person's name, their films, their portrait in the background and a film strip of scenes from their own trailers or film uploads, with the Bitcoin FilmFest logo.
- Bitcoin Shooter has no public portrait, so his card uses a scene from No More Inflation in the background.

## 2026-12-14 — Route inventory brought up to date

- The route inventory (`SITEMAP-PLAN.md` and `site/_data/sitemap.json`) still carried the September counts. It now matches the current build: 224 generated pages, 184 of them public (78 films, 7 companies, 10 filmmaker profiles, 30 Reel entries, 34 press-room pages, 20 core pages) and 37 old-address redirects. Six public pages that were missing from the written list are now in it.
- The public `/sitemap/` page and `sitemap.xml` are generated from the pages themselves and were already correct; no page was added or removed.

## 2026-12-14 — Filmmaker profiles, batch 2

- Nine new filmmaker profile pages under `/cinema/people/`: Drew Garcia (HodL), Manuel Sanabria (Hotel Bitcoin), Bitcoin Shooter, the working name of Maiku Tsukai (No More Inflation, Comeback Country), Juan Pablo Mejía (Revolución Bitcoin), Halana Mediavilla (Dirty Coin), Javier Borrayo (Immutable Democracy, Immutable History), Parker Worthington (My Trust in You Is Broken, Finding Home), Rob Johnson (Bitcoiners) and Jessica Solce (Death Athletic, Forging a Country).
- Each profile links to its film pages and lists the public sources its facts come from. Eight have a credited portrait from a public page (Garcia, Sanabria, Mejía, Mediavilla, Borrayo, Solce, Worthington, and a podcast video still of Johnson); Bitcoin Shooter has none because only silhouettes of him are public.

## 2026-12-13 — Reel: five new Chronicle entries, bigger dates

- Five new Chronicle entries on `/reel/`: the Forbes interview with Adrian Grenier on SELF CUSTODY, Tristan Thompson starring in Jason Zada's SATOSHI (The National), PLANET BITCOIN: EPISODE II, the Leipzig court's 40,000 BTC offer in the Movie2k trial (adjacent), and Bitfinex's 14 YEARS SAILING TOGETHER by Nosa Igbinedion.
- Chronicle dates are larger (1rem, was 0.75rem), and each entry's "Read more →" link now sits under its date in the left column instead of under the headline. The date column is 9.5rem wide on screens 40rem and up; on phones each entry stacks, with the date and "Read more →" on one line above the headline.

## 2026-12-13 — BFF’27 early-bird pass renamed Pre-Release Pass

- `/27/`, the BFF’26 page and the BFF’26 press pages (English and Polish) now call the first ticket tier the Pre-Release Pass instead of the early-bird pass. Price (55,555 sats), the 100-ticket cap and the 31 December 2026 end date are unchanged.
- The checkout dialog title now reads Pre-Release Pass whatever name the ticket API returns; the ticket type's internal id (`early-bird`) is unchanged.
- Ticket privacy terms explain that invoice descriptions may include the buyer's e-mail address.

## 2026-12-11 — Home page: testimonials on paper, BFF Minis link

- The home page quote rotator no longer carries a heading and now sits on a paper-coloured card instead of directly on the blue screen, which also gives the quote text stronger contrast.
- The edition list on the home page has a new row, BFF Minis, linking to Minis & roadshows (`/festivals/roadshows/`).

## 2026-12-11 — Guest testimonials: rotator on home and /27/, full set on /26/

- All BFF'26 guest quotes now live in one data file, `site/_data/testimonials.yml` (41 quotes, up from 30; 11 added). A new quote is added there once.
- New rotating quote block (`_includes/testimonials.html`, `assets/js/testimonials.js`): one quote at a time fading to the next, random order, no buttons or links, paused on hover and under reduced motion, and every quote stays visible as a list when JavaScript is off. Shown on the home page (12 quotes) and in the ticket section of `/27/` (14 quotes).
- `/26/#says` is now generated from the same file and laid out in two columns.
- Home page: the edition list now also shows BFF’25, BFF’24 and BFF’23 (archive links) under BFF’26, next to the existing BFF’27 and BFF’26 rows.

## 2026-12-10 — Seeking Satoshi and Silk Road film pages

- Corrected SEEKING SATOSHI production credits, linked the broadcaster and a clearly labelled Channel 4 clip, and removed artwork whose reuse permission is unconfirmed.
- Corrected SILK ROAD (2021) runtime to 112 minutes.

## 2026-12-09 — Free at Sea film page rename

- Rename the film page to Free at Sea, add a new title card, and keep the former page address as a redirect.

## 2026-12-09 — Film pages: working trailers and IMDb links

- 19 film pages now play the film's own official trailer. Before, they pointed to another film's trailer (Cold Wallet, Bitcoin: The End of Money), a removed video (Banking on Bitcoin, Cryptopia, Life on Bitcoin, Searching for Satoshi, The Rise and Rise of Bitcoin), a link that could not be played (Everyone Is Lying to You for Money, Finding Satoshi, Gods of Their Own Religion), or no trailer at all (Banking on Africa, Bond to Unbind, Menger, The Fall of 2008, Satoshi: The Creation of Bitcoin).
- Where the existing trailer worked but came from a reviewer or a news site, it was swapped for the official upload (The Gimp and the Hitman, The New Radical, Immutable History, Revolución Bitcoin).
- 15 pages gained an IMDb link, each checked against the IMDb title page for the same title and year.
- Not changed in this entry: posters, stills, and factual corrections (they follow in separate entries).

## 2026-12-09 — Title cards for films without artwork, filmmaker portraits

- 33 film pages that had no poster or still now carry a Bitcoin FilmFest title card (portrait 800 x 1200, one colour per film), so every film row and every filmmaker profile shows an image. The cards are labelled "Title card by Bitcoin FilmFest (not official artwork)" and are replaced as soon as the rights holder sends a poster.
- Film rows fall back to the first still when a film has stills but no poster.
- Filmmaker profiles show a portrait next to the name, larger film thumbnails, and a photo in the Filmmakers list. First portrait: Kyle Huber (conference speaker photo, credited with a link to its source).

## 2026-12-08 — Film page removed: The Satoshi Affair

- Removed `/cinema/films/the-satoshi-affair/` at the owner's request. The film is based on Andrew O'Hagan's article about Craig Wright, who falsely claimed to be Satoshi Nakamoto; the page described it as a Satoshi film without saying so. The route now returns 404.
- The 2024 Reel entry about the film stays, as plain text without the dead link.

## 2026-12-08 — Filmmaker profiles (new page type)

- Added a Filmmakers section under Cinema (`/cinema/people/`) with one profile per person: role, links, films in the database and sources. First profile: Kyle Huber, director of the Bigger Than Bitcoin series and Build on Bitcoin: The Bulgarian Journey.
- Filmmaker pages carry Person structured data, appear on the site map and are linked from the Cinema hub. Profiles use public sources only; no photo is used until the person confirms one.
- Film rows: poster thumbnails are now a fixed small size (they rendered at full poster size) and statuses such as `in_production` print as "in production".

## 2026-12-08 — Add Network Effect film page

- New film page `/cinema/films/network-effect/`: Jenna Reid's documentary about Bitcoin Ekasi, South Africa (BFF'25 Pitching Rabbits winner, in post-production). Facts from the Geyser campaign and The Crypto Radio coverage.

## 2026-12-08 — Reel: 16 new Chronicle entries, 11 withdrawn ones removed

- Added 16 Chronicle records to the Reel, including the BTC Prague booth (2023), Bitcoin FilmFest Mini in Berlin, Goa and Chiang Mai, and recent film releases.
- Freedom Fest UK is now listed as a Bitcoin FilmFest Mini.
- Removed 11 records the owner had already withdrawn from the Reel.

## 2026-12-05 — Film pages: Self Custody series, Dirty Coin streaming

- Self Custody: added the eight-episode series now in development with Adrian Grenier and Matthew Carnahan (Deadline, 3 December 2026).
- Dirty Coin: now free on Tubi and on Documentary+; added both watch links, the Festival de las Flores 2025 award, and the source. Dropped the expired Kinema listing from where to watch.

## 2026-12-05 — Small front-end fixes

- Kept the festival menu links and dates within the screen on phones.
- Delayed loading below-the-fold BFF’24 artwork to make the page lighter on first visit.
- The Immutable History page now embeds the full film from YouTube, labelled "Full film", instead of a Vimeo trailer that visitors could not open.

## 2026-12-05 — Press FAQ for BFF’27

- Updated the English and Polish press FAQ for the next festival, keeping its existing addresses.

## 2026-12-05 — Reel: last news from the X archive

- Added eight film news items found in the last pass over the Bitcoin FilmFest X archive: Bitcoin Is Beautiful (2023), Tuttle Twins "Bitcoin and the Beast" (2023), Futurama "How the West Was 1010001" (2023), Who Is Bitcoin? (2023), The Legendary Treasure of Satoshi Nakamoto (2024), Inside Peru's Hidden Bitcoin Revolution (2024), Tuttle Twins "A Bitcoin Bash & Corrupted Cash" (2024) and Inconfiscable (2025). Each is dated to its release or air date.

## 2026-12-04 — Film page: One Attempt Remaining status

- Added the film's real stage to the One Attempt Remaining page: shot from March 2026 in Los Angeles, Long Beach and Puerto Plata, now in post-production, no release date, trailer or official stills yet. Added three sources.

## 2026-12-04 — Press room design

- Gave the English and Polish 2026 press hub the main site's navigation and footer, and made press pages darker and easier to read.
- Moved the other 2026 press pages (articles, FAQ and info-base, English and Polish) onto the same navigation, footer and readable dark layout.
- Gave the press kit page (logos, laurels, posters, rabbit, colours and type) the main site's navigation and footer, with a darker, roomier layout and larger text; all downloads and links are unchanged.

## 2026-12-04 — Film page details

- Fixed film viewing details and missing film information, removed stray separators, and stopped placeholder trailer links from appearing.
- Awards and screenings on film pages now read as plain sentences instead of raw data (The Fall of 2008).
- Fixed broken links in film pages, Reel stories and the BFF’26 page, and removed a private source from a film page.

## 2026-12-04 — Film pages: hero no longer squeezes or cuts off the title

- On film pages with a poster, the title, type line, chips and synopsis could be squeezed into a thin column or cut off at the top of the hero, on phones and tablets and on a few desktop pages. The hero now grows to fit its text, the poster sits above the text on phones, and long titles and platform chips wrap instead of running out of the box.
- Film pages with a backdrop but no poster use the full width for their text.
- Film hero text now has a dark translucent backdrop for readability over bright artwork; the type line on plain film pages is darker too.

## 2026-12-03 — Film page: Tuttle Twins corrected

- Rewrote the Tuttle Twins page from sources. The old page named the wrong studio (Libertas Media), gave a wrong release date and a placeholder trailer link, and mentioned DVD sales. It now credits Angel Studios and the Harmon Brothers, Connor Boyack's books and the two Bitcoin episodes (Bitcoin and the Beast, 2023; A Bitcoin Bash & Corrupted Cash, 2024), with Angel and press-release sources.

## 2026-12-02 — Reel page backdrop, BFF’25 photo ledgers edge to edge

- The Reel overview page opens with the same soft blurred photo across the top of the screen as the Reel entries, and its title is bold.
- On the BFF’25 page the two photo grids (the 20 highlights and the full archive) now run edge to edge across the screen, like the photo rail above them, instead of sitting in a narrower column. The photo rails on the BFF’25, ’26 and ’27 pages already ran edge to edge.

## 2026-12-02 — BFF’26 press room: soft photo backdrop and bold titles

- The 17 press-room articles (English and Polish) now open with the same soft, blurred photo spread across the top of the page that the Reel entries have, using each article's own photo. Article titles are bold.

## 2026-12-01 — Reel entries: softly blurred picture behind the headline, film posters on interviews

- Every Reel entry now opens with a soft, blurred picture spread across the full width of the cinema screen from its top edge, fading out below the headline. Entries about a specific film use that film's poster; the rest use a photo from festival archives.
- The generic Bitcoin FilmFest 2027 banner (rabbit, dates) no longer appears at the top of every Reel entry. It remains the default preview card when a link is shared.
- The five interviews about a specific film (DARE TO DREAM, DIRTY COIN, DEATH ATHLETIC, UNBANKABLE, GODS OF THEIR OWN RELIGION) also show that film's poster on the left of the headline. Link previews for these five use the poster too.

## 2026-12-01 — BFF’27 ticket terms and privacy

- Add ticket terms, refund policy and privacy information; link them from the ticket section and checkout.
- Say that the ticket link is e-mailed after payment (the ticket Worker now sends it).

## 2026-11-30 — Film page: Parallel Space

- Added a film page for Parallel Space, Martin Piga's documentary in development about people building structures outside state power, with the CinePunkt teaser, credits, the DocsBarcelona Pro 2026 DOCXS Consultancy Award and its 2025 Bitcoin FilmFest programme appearance, at the owner's request. No poster or stills yet: rights are still to be confirmed with the producer.

## 2026-11-30 — Film page: BitChamler

- Added a film page for BitChamler, the Serbian documentary series about turning river scrap into Bitcoin, at the owner's request.

## 2026-11-29 — Credits: Fernando Martins removed

- Fernando Martins is no longer listed in the Support crew on the credits page, at the owner's request.

## 2026-11-29 — Two Bitcoin documentary stories added to the Chronicle

- Added CBC's streaming listing for Searching for Satoshi and Cointelegraph's documentary on Bitcoin in Cuba.

## 2026-11-28 — Trailers, Warsaw map and photo gallery now fill the cinema screen

- Embedded trailers on every film page and on the Bitcoin Cinema Podcast page now run edge to edge across the screen, like a projection, instead of stopping at about 60% of its width. The "Trailer" label and the link below stay in the text column.
- The Warsaw map on the BFF'26 page also runs edge to edge.
- The photo gallery now shows two columns of photos edge to edge, in their original proportions with no cropping, instead of one narrow column (one column on phones). The page is about three times shorter.

## 2026-11-28 — Reel Chronicle: news since September, Doug Liman's Bitcoin removed

- Five new Chronicle entries (owner-approved): Blood Before Bitcoin on Prime Video, Bigger Than Bitcoin Ep. 2 (Indonesia) free on YouTube and Nostr, Tristan Thompson joins Jason Zada's Satoshi, RTBF streams La Révolution Bitcoin, and Bitcoin FilmFest's partnership with Freedom Fest UK in Manchester.
- The Bitfest (The Six Billion Dollar Man) and The Hague (Finding Satoshi) screenings move to their event dates, 19 and 21 November; the Bitfest entry now names the Bitflix programme.
- All five entries about Doug Liman's Bitcoin (formerly Killing Satoshi) are removed from the Chronicle (owner decision).

## 2026-11-28 — Follow the Money: five films, not six

- Follow the Money: list all five released films with their YouTube links and directors (parts 4 Argentina and 5 Lebanon were missing). The page said six parts; only five are published.

## 2026-11-28 — Credits: one contributor is now listed as "Gadaj" with a Nostr link

- One contributor is now listed on the Credits page by his Nostr name, "Gadaj", instead of his full name, at his request. The link opens his Nostr profile instead of his X account.

## 2026-11-27 — Reel Chronicle: film titles, seven new entries, old newsletter links; three film pages added, Dutch & Razzlekhan removed

- Chronicle film titles are now bold capitals. A title with a film page on this site gets an orange marker stripe and links to that page.
- The Chronicle's left column shows only the date; the source name and category label are gone. Every entry keeps its "Read more" link.
- Seven new Chronicle entries (owner-approved): the first Bitcoin FilmFest at Kinoteka (March 2023), The Bitcoin Executor casting call, the Searching for Satoshi announcement, Anatomy of Bitcoin, Blood Before Bitcoin, Filmweb's BFF24 partnership, and the Tuttle Twins Season 3 premiere.
- The Lightning Luminary entry now links to the live Summer 2024 Bitcoin Cinema Digest instead of a dead page.
- Thirteen old newsletter addresses (for example /june-2024/ and /newsletters/2024-01/) now redirect to their Bitcoin Cinema Digest pages in the Reel archive.
- Dutch & Razzlekhan: remove the film page (owner decision). /cinema/films/dutch-and-razzlekhan/ now returns 404.
- MaxisClub in the BFF26 Golden Rabbits entry now links to The Maxis Club Show page.
- New film pages: Follow the Money (Peter McCormack series), Bigger Than Bitcoin (My First Bitcoin series) and Block 170: The First Transaction (animated short). Their Reel entries link to them.

## 2026-11-27 — Correct Unbanked and Unbankable film credits

- Unbanked: show directors David Kuhn and Lauren Sieckmann and correct the Bitcoin description using the film team’s sources.
- Unbankable: correct the production company, filming-country description and use the filmmaker’s 70-minute festival-listing runtime; add the film’s own credits and BFF interview sources. Runtime varies across listings.

## 2026-11-26 — Take down the Satoshi (Jason Zada) page for now

- Satoshi (Jason Zada): remove the film page and its page test. The project is still only announced, with filming planned for spring 2027. The page may return when there is more to show.

## 2026-11-22 — BFF’27 checkout recovery and accessibility

- Show the private ticket link before payment and restore saved links on the same browser; validate links before displaying them.
- Disable checkout until availability is known, improve unavailable and no-JavaScript guidance, invoice copying, focus, errors and privacy wording; remove unverified address and zap promotion.
- Require a confirmed code and matching order amount before displaying an invoice. The matching Worker still needs deployment and independent security review before launch.

## 2026-11-21 — Add Coined in Watercolor, fill in Bond to Unbind

- Coined in Watercolor: new page for Gavin Robertson's documentary about the watercolor artist TJ Murphy, premiered at Bitcoin FilmFest 2026, with the YouTube link and the festival poster.
- Bond to Unbind: add the director (Tomer Kantor), Proof of Work Media, the free YouTube link and the March 26, 2023 Bitcoin FilmFest screening with its sources.

## 2026-11-19 — Add Anatomy of Bitcoin, rewrite Maxis Club Show and Bitcoin and Friends pages

- Anatomy of Bitcoin: new page for the open-source, community-funded film led by Pedro, with clips, the 3D explorer, GitHub source and the Plan B Lugano 2023 screening.
- The Maxis Club Show: replace the generic talk-show description with the real animated sitcom (Chapters 1 to 3), the Geyser funding, and the BFF26 Golden Rabbit for Best Short.
- Bitcoin and Friends: correct the series to the 2019 adult animated comedy (eight episodes, Uncle Chris Productions), replace the placeholder trailer link and add the Bitcoin.com News and Decrypt sources.

## 2026-11-19 — The Satoshi Mystery credits

- Add Leslie Menahem and Rémi Forte to the writer credit (per Unifrance) and drop the expired ARTE availability date.

## 2026-11-18 — Immutable History page corrected, linked to Immutable Democracy

- Immutable History: replace wrong credits (Andreas Antonopoulos, Bitcoin Design Community, 58 min, invented trailer link) with the real film: Chapter 1 by Javier Borrayo for Simple Proof, about Screven County, Georgia. Add the real trailer, full-film links and the Simple Proof sources.
- The page now also covers the earlier Immutable Democracy film, and Immutable Democracy links back to it.

## 2026-11-15 — Build on Bitcoin and The Legend of Landi page fixes

- Build on Bitcoin: add the teaser post, Geyser and creator links, point the podcast source at the actual episode, and align the description with the director's own wording.
- The Legend of Landi: fix the Free Cities Podcast link, note that the official site is now titled Free at Sea, remove the unconfirmed Summer 2027 release date and unverified claims about the filmmaker.

## 2026-11-15 — Bitcoin Season and Dare to Dream page updates

- Bitcoin Season: add Stacey Herbert to the cast, the July 13, 2026 worldwide YouTube release, the official trailer link and an interview source.
- Dare to Dream: add the official trailer, official site, Apple TV and Tubi links, DVD date and the profit pledge to Bitcoin Beach; list Graham Rittener as producer.

## 2026-11-15 — Add Lekker Feeling to the cinema catalogue

- Added a sourced profile for Lekker Feeling: A Bitcoin Ekasi Story (2023 short documentary, 14 minutes, free on YouTube), directed by Alexander Heil and produced and written by Aubrey Strobel. The poster is the official premiere poster from the film's site. The page carries the BFF'24 ShortFest screening that the BFF'24 edition record lists.

## 2026-11-10 — Remove dead source link

- Remove the defunct Looking Glass Education link from The Bitcoin Executor sources (domain no longer resolves; reported by the filmmaker).

## 2026-11-10 — Film production status and cast

- Clarify unreleased film status on profiles and metadata; update The Bitcoin Executor production status and cast.

## 2026-11-09 — Add 16 Chronicle entries from the Bitcoin FilmFest X archive

- Completed the review of the @bitcoinfilmfest X/Twitter archive for the Bitcoin Cinema Chronicle: 16 new verified milestones, N0099 and N0110-N0124 (124 entries in total).
- New entries cover the first Golden Rabbit winners (BFF23), the BFF Mini editions in Lisbon, San Salvador, Cape Town and Funchal, the Pitch Your Movie win at BFF24, the Bitcoin FilmFest movie night in Dublin, and releases, premieres and awards for Block 170, the first Nostr documentary, Bitcoin & Friends, Revolución Bitcoin, The Maxis Club Show, Death Athletic, Forging a Country, Dirty Coin and UNBANKED.
- Each item is dated to the verified event, not the announcement, and links a public source. Announcements, teasers, ticket promotion and unverified premieres were left out.

## 2026-11-08 — BFF’27 checkout: discount codes

- `/27/` checkout dialog: a small "Have a code?" field. The price per ticket updates as soon as a valid code is typed, and the invoice uses that price. A link with `?code=…` opens the dialog with the code already filled in. Codes work only in this form, not with the Lightning address or zaps.
- Needs the matching bff-tickets Worker version: deploy the Worker first, then publish this.

## 2026-11-08 — BFF’27 early-bird tickets on sale

- `/27/`: `bff27_tickets_api` is set, so both ticket buttons open the Lightning checkout (55,555 sats, until 31 December 2026). The tickets section says the early bird is on sale and lists the two other ways to pay: a Lightning address and a Nostr zap, each with the e-mail in the note. On-chain is no longer listed, the checkout does not take it.
- The early-bird pass is capped at 100 tickets; the page says so, and the buttons turn to "Sold out" when they are gone.
- Payments go straight to bitcoinfilmfest@getalby.com. Tested live with real sats on all three ways to pay before switching on.
- To switch sales off, remove `bff27_tickets_api` from `_config.yml`: the page goes back to "Tickets coming soon".

## 2026-11-08 — Sister event: Revolution.Rocks

- The Minis & roadshows page (`/festivals/roadshows/`) lists Revolution.Rocks, a free music night at Samo Centrum in Warsaw on 25 June 2027, as a sister event of the Warsaw edition, with a link to revolution.rocks.

## 2026-11-07 — BFF’27 tickets block redesigned as a ticket with a stub

- `/27/`: the tickets section now shows an early-bird pass (a paper ticket with a tear-off stub) and a short "Pay with Bitcoin" panel. Still no price or link: the stub button stays "Tickets coming soon" until the ticket URL exists.
- Layout holds on desktop, tablet and phone.
- Checkout on the page, ready but switched off: once `bff27_tickets_api` is set in `_config.yml`, both ticket buttons open a Lightning checkout (invoice QR, then the ticket QR) served by the bff-tickets Worker. Until then the page looks and behaves as before, plus one small script that does nothing.

## 2026-11-07 — Mark Hummingbird: The Bitcoin Jungle Story as released

- The film is no longer labelled "upcoming". The full film is free on YouTube and also on IndeeHub.studio, both already listed on its page, so the status is now "released". Nothing else on the page changed.


## 2026-11-07 — Enrich the six newest film and series pages with trailers, stills, credits and sources

- Forging a Country, The Man Who Wouldn't Cry, My Trust in You Is Broken, Finding Home, Bitcoin Castle and Bitcoin Video Magazine now carry the extra material their official sources provide. Anything that could not be sourced is left out.
- Trailers: official trailers added for Forging a Country (Encode Productions), The Man Who Wouldn't Cry (director's Vimeo) and Bitcoin Video Magazine (channel promo). My Trust in You Is Broken now embeds the official BTCPay Server trailer; the Bitcoin FilmFest 2024 trailer stays as a link. Finding Home links the series trailer on IndeeHub, which cannot be embedded.
- Images: four official press stills for The Man Who Wouldn't Cry, one official still for Forging a Country, the official series poster for Finding Home plus the episode 2 and 3 posters. Bitcoin Castle still has no official artwork and shows none.
- Credits, IMDb and festivals: full crew, IMDb link and the festival awards listed on IMDb for The Man Who Wouldn't Cry; producer, cinematographers, IMDb link and the Teatro Nacional world premiere for Forging a Country; per-episode credits from the official posters for Finding Home; music, sound, editing and gaffer credits for Bitcoin Castle; the Bitcoin FilmFest 2026 segment and Issue dates for Bitcoin Video Magazine.
- Film template: the trailer field now also embeds Vimeo links and labels the fallback link by platform; a new optional `crew` list adds role rows to the film details; an `imdb` ID is published as `sameAs` in the Movie structured data.
- Sitemap: the six pages already appeared in `sitemap.xml`; each now sets `last_modified_at: 2026-11-07` so its `lastmod` reflects the content change instead of the build time.

## 2026-11-07 — Add five film and series profiles to the cinema catalogue

- Added sourced profiles for The Man Who Wouldn't Cry (2021 Swedish short), My Trust in You Is Broken (2024 documentary, 42 minutes), Finding Home (documentary series), Bitcoin Castle (2020 German short, double Golden Rabbit winner at BFF'26) and Bitcoin Video Magazine (video series, with its Bitcoin Motorcycle Diaries chapter shown at BFF'26).
- Four pages use an official poster, title card or channel logo with credit; Bitcoin Castle has no official artwork and shows none. Each page carries only the festival selections and awards that Bitcoin FilmFest's public programme and press pages confirm.

## 2026-11-07 — Add Jessica Solce's Forging a Country to the cinema catalogue

- Added a sourced profile for the 2024 short documentary on President Nayib Bukele's re-election (33 minutes, free on YouTube). The poster is the official title card from the Encode Productions upload. Bitcoin FilmFest did not screen the film, so the page carries no festival selection.

## 2026-11-05 — Add Jason Zada's Satoshi to the cinema catalogue

- Added a sourced profile for the planned feature, separate from similarly titled films. Spring 2027 filming is planned; the release date is not announced.

## 2026-11-01 — Remove the Dwadzieścia Jeden social card from the site

- Deleted `assets/images/social/whitepaper-18-og.jpg`. It was the Dwadzieścia Jeden (21 Bitcoin Polska) card, with Polish text and their logo, and no page has used it since the BFF card `whitepaper-18-bff-og.jpg` replaced it. Every page on the site now points to a Bitcoin FilmFest image.

## 2026-11-01 — White paper: own 18th-birthday card, one canonical page, footer link

- `/bitcoin-whitepaper/` is now the one canonical white paper page. Its social card is the new Bitcoin FilmFest 18th-birthday graphic `assets/images/social/whitepaper-18-bff-og.jpg` (blue cinema screen, paper with party hat, cake, cinema seats; BFF logo and Syne Mono / Courier Prime lettering, English only). The earlier card `whitepaper-18-og.jpg` stays in place for caches.
- `/whitepaper/` (the 2026-10-30 standalone copy of the same text) is now a legacy stub: `redirect_to: /bitcoin-whitepaper/` (meta refresh + canonical to the new page), `noindex, follow`, kept out of the sitemap, carrying the same social card. GitHub Pages cannot send a 301, so the old URL keeps answering 200 and forwards in the browser.
- The shared footer links "Bitcoin white paper" next to "Site map" on every page. The Chronicle entry on UNBANKED now links to `/bitcoin-whitepaper/`. `/bitcoin.pdf` is unchanged.

## 2026-10-31 — Bitcoin white paper, 18 years: /bitcoin-whitepaper/

- Added `/bitcoin-whitepaper/`, the Bitcoin white paper (Satoshi Nakamoto, 31 October 2008) as a full reading page inside the shared cinema shell on the paper screen: anniversary lede, PDF download card linking `/bitcoin.pdf`, section contents 1–12, all text with the seven figures, the four equations (MathML), the C listing, the results and the references, and a closing note linking the Polish reading version (translation by meeDamian). Page-scoped styles (`.wp-page`) live at the end of `cinema-frame.css`; figures are in `assets/images/whitepaper/`.
- The page's social card is the new 18th-anniversary graphic `assets/images/social/whitepaper-18-og.jpg` (1200×630), set through the page's `image:` front matter. The site-wide default card is unchanged. `/bitcoin.pdf` is the same unmodified file added on 2026-10-30; `/whitepaper/` stays as it was.
- Added the page to `llms.txt`.

## 2026-10-31 — Chronicle links to the white paper

- The Chronicle entry on UNBANKED (17th anniversary of the Bitcoin White Paper) now links "Bitcoin White Paper" to `/whitepaper/`.

## 2026-10-30 — Bitcoin white paper at /whitepaper/

- Added `/whitepaper/`, the Bitcoin white paper by Satoshi Nakamoto as readable text (title, abstract, sections, figures, equations, references) in the site's paper look, and `/bitcoin.pdf`, the original PDF, byte-for-byte unmodified (SHA-256 `b1674191…f553`). The page links the original PDF at the top and in a slim thank-you bar at the bottom, which also shows the hash and a quiet link home. It is standalone HTML like `/presskit/` and carries the GoatCounter snippet.

## 2026-10-29 — Signup form moves from FormSubmit to Cloudflare

- The footer form now posts to our own `bff-signup` Cloudflare Worker and stores e-mails and npubs in a D1 table, because FormSubmit was down (HTTP 521) and signups were failing. The form looks and behaves the same; the spam blocklist and honeypot still apply.

## 2026-10-28 — Bitcoin Cinema Chronicle: full reviewed news log

- `/reel/#chronicle` now carries all 108 reviewed News Log entries (N0001 to N0109), up from 10. Files come from the editorial export `sync_public_chronicle.py`; the 10 existing curated entries keep their text and gain `news_id`, `date_precision`, `source_url` and `category`.
- Entries show a category label (cinema, industry, adjacent) and an approximate date when only the month or year is known (`display_date`). "Read more" uses `source_url`, falling back to the old `link` key.
- The press and media page links to the Chronicle.
- Long source names (for example `dutchbitcoinembassy.com`) now wrap inside the date column instead of running into the headline.

## 2026-10-26 — AI doors: Markdown copies and AI robots policy

- Pages built from the shared layout now have a Markdown copy at the same path with `.md` added (`/about/` is `/about/index.md`, the homepage is `/index.md`). `scripts/build_markdown_copies.py` writes the copies after the Jekyll build in `deploy-pages.yml`, from the same HTML, and each page links its copy from `<head>` with `<link rel="alternate" type="text/markdown">`. Built pages are the only source, so the copies follow every content change. 123 pages have a copy. The standalone `/26/press/` pages and `/presskit/` do not use the shared head and have none yet.
- `robots.txt` adds `Content-Signal: search=yes, ai-input=yes, ai-train=no` and disallows the training crawlers (GPTBot, ClaudeBot, CCBot, Applebot-Extended, Meta-ExternalAgent, Amazonbot, Bytespider, cohere-training-data-crawler). Search and user-triggered fetchers stay allowed.
- `llms.txt` says where the Markdown copies are.

## 2026-10-26 — Analytics on press pages

- Added the GoatCounter snippet to the 34 hand-written pages under `/26/press/` and to `/presskit/`. They are standalone HTML and did not use the shared layout, so visits to them were not counted.

## 2026-10-22 — Signup spam filter

- The footer signup form now drops submissions from the `maxxspace` spam domain. FormSubmit discards them server-side through its `_blacklist` field, and the browser skips the request. Blocked phrases live in `subscribe_blocklist` in `site/_config.yml`.

## 2026-10-20 — Studio Gulch profiles removed

- Removed the Studio Gulch company profile and its two short film profiles (*Bitcoin is like a tidal wave...*, *Not everyone is prepared to pay the Bitcoin Toll of Hormuz...*), added earlier the same day. They are too small for the Cinema database.

## 2026-10-19 — BFF26 Future of Money AI Film Contest winner

- Added the public Chronicle record for *The Agreement* by Nartamoto, chosen by live audience vote at BFF26 on 7 June 2026 and awarded 1,500,000 sats.


## 2026-10-15 — HodL film profile

- Added a film profile for *HodL* (2020, 3-minute short by The Garcia Brothers, Ice Cream Entertainment) at `/cinema/films/hodl/`, with cast, credits, the Bitcoin angle, where to watch (YouTube, IndeeHub), its BFF'24 ShortFest screening and its Best Short Golden Rabbit.
- The BFF'24 Best Short row on `/awards/` now links to the new profile.

## 2026-10-14 — Films hub title and intro

- The `/cinema/films/` page now has the title "Bitcoin Movies & Documentaries: The Complete List", a matching heading and an answer-first intro that states what the list is, how many titles it holds and what qualifies. The counts are generated from the film files.

## 2026-10-13 — SEO metadata fixes

- Film pages without a hand-written description now use their own synopsis (trimmed) as the search snippet instead of the generic homepage line.
- BFF'27 Festival structured data: added the Kinoteka street address and an image, and the festival name no longer repeats the site title.
- Organization structured data now states the founding year (2022). `llms.txt` and `/about/` state the same story everywhere: project founded late 2022, first festival March 2023. `llms.txt` also mentions the film pages' Movie markup.
- The private effect-lab page is no longer listed in the sitemap.

## 2026-10-11 — IndexNow key file

- Added the IndexNow verification key file at the site root so new and updated pages can be submitted to Bing and other participating search engines. No visible page changes.

## 2026-10-09 — Press kit current-edition assets only

- Replaced the visible BFF’26 blue laurel with a 2027 version and made 2027 award-laurel file names/card labels explicit. Added a sponsor-free vertical BFF’27 poster alongside the horizontal one.
- Hid BFF’26 event/selection laurels and posters from the current `/presskit/` index; the original BFF’26 poster files remain available for existing BFF’26 press-room links. The current press kit brand heading stays year-neutral.

## 2026-10-09 — BFF'27 social artwork and press kit

- Created BFF'27 poster artwork from the existing BFF'26 horizontal poster, changing the year and dates to June 24–27, 2027, and created a 1200×630 OG/social card. Updated the BFF'27 page, site-wide default social image and explicit BFF'26 preview image so edition shares use the correct edition.
- Added matching 2027 event and Official Selection laurels, carrying forward the original laurel artwork with the year updated.
- Expanded partner logo choices with the original wordmark PNG/SVG and blue-outline icon. Updated the press kit to make logos, laurels, posters and rabbit distinct, and explain that laurels are only for films selected or awarded at BFF; partners may choose the logo version that suits their layout.
- Added BFF'27 poster and laurels cards, and updated the press-kit social preview, edition header and footer.

## 2026-10-09 — Press kit: logos, laurels, posters and rabbit

- Reorganised `/presskit/` into Logos, Laurels, Posters, Rabbit, and Colors & Type, with a jump menu at the top.
- Moved the blue BFF’26 square (`bff26-minilogo.png`, now `bff26-laurels-blue.png`) into Laurels. Posters and the rabbit mascot now have their own sections instead of sitting under Logos.
- Added the gradient icon and wordmark logos and a vector icon (SVG), the general white laurels, the four BFF’26 award laurels (web size), the five BFF’24 archive laurels, a sponsor-free BFF’26 poster, the BFF’24 poster, and the rabbit mark, ears and roadshow-car artwork.

## 2026-10-09 — Press kit shortcuts and 404 redirect

- Added `/logo/`, `/logos/`, `/laurels/`, `/26/logo/`, `/26/logos/` and `/26/laurels/` as noindex redirects to `/presskit/`. They are excluded from the sitemap.
- The custom 404 page now shows a short countdown and sends visitors to the home page after 8 seconds. The link choices stay visible, and the script loads only on that page.

## 2026-10-05 — GoatCounter analytics

- Added the GoatCounter privacy-friendly analytics snippet to the shared cinema layout (`_layouts/default.html`), so every page reports to `bitcoinfilmfest.goatcounter.com`. Cookieless, ~3.5 KB, loads asynchronously before `</body>`.

## 2026-10-04 — BFF’26 presented-title count (local draft)

- Replaced the aggregate “16 films screened” claim on `/26/` and the BFF’26 recap statistics on `/27/` with “18 titles presented”. Clarified that the titles were at different stages of development, including concepts.
- Preserved all 18 named recap titles. No individual title was assigned a completion stage or a new screening claim.
- Added a regression test for the 18 unique titles and the distinction between presentations and finished-film screenings. These changes remain local; no publication is implied.

## 2026-10-04 — BFF’27 gallery caption containment and contrast

- Constrained the photo rail to the cinema screen instead of the viewport. The old viewport-wide rail put caption letters outside `.screen-canvas` and they were clipped on phones and desktops.
- Switched the hero caption and section numbers to dark ink on blue, and the archive explanation to paper on black. The targeted small-text checks now meet 4.5:1 contrast.
- Added `scripts/check_bff27_readability_browser.py`: optional Playwright checks all caption characters against clipping ancestors, checks small-text contrast, and covers nine widths from 320 to 1920 px. Requires Playwright plus Chromium; accepts a generated site directory or HTTP origin.
- Page content, festival facts, shared cinema framing, and other edition pages are unchanged.

## 2026-10-04 — Homepage rabbit fix, BFF’27 landing page, mobile touch-target pass

- Homepage: below 64rem Mr. Rabbit used to sit on top of the Enter / Rewind / Join rows. He is now smaller and tucked into the bottom corner of the hero, which has matching bottom padding. Verified with a bounding-box sweep from 320 to 1920 px: no overlap with any text, no horizontal scroll.
- `/27/` rebuilt as a landing page in the BFF’26 / BFF’25 style: hero with a disabled “Tickets coming soon” button and a “Tell me first” email link, what is BFF, BFF’26 in numbers, what to expect, the four-day rhythm (Thursday opening party, Friday films and panels, Saturday films, workshops and side events, Sunday gala, awards and goodbye party), a tickets block, the film call, collaboration links, BFF’26 friends logos, photo rail and a FAQ. Venue reads “Kinoteka, Warsaw”. The page says plainly that the programme is not announced and the four days follow the BFF’26 rhythm.
- The two ticket placeholders are marked in a comment at the top of `site/27.md`; swap them for a link when the ticket URL exists.
- `check_bff27_page.py` and `test_bff27_page.py` now assert the landing-page contract (ticket placeholder, venue, day headings) instead of the old early-bird wording.
- Mobile pass (≤ 40rem): standalone text links on the homepage, edition pages, Reel tabs, back links, sources, contact and sitemap now have a 44 px touch target; the smallest BFF’26 and BFF’25 labels are lifted to 12 px.
- Press kit and `/26/press/` (36 pages, EN and PL): removed the stale “Tickets” and “Get a ticket” header and footer links; BFF’26 is over.
- `/26/` is unchanged on purpose.

## 2026-10-02 — Homepage hero text moves right, clear of the logo

- On screens 1024px and wider, the homepage title, tagline and showtimes now sit on the right half of the blue screen. Before, they printed over the large BFF aperture logo in the background art on the left.
- The block keeps a right margin so the showtimes stay clear of Mr. Rabbit's camera. Tablet portrait and phone layouts are unchanged.
- Verified with a local Jekyll build and screenshots at 1919, 1366, 1024 and 390px wide.

## 2026-09-30 — Style the missing-page route

- Replaced the bare 404 with a missing-frame page using the shared BFF cinema layout and paper-screen treatment.
- Added links to the lobby, Cinema hub and BFF’27, and kept the error page out of search results.
- Verified the generated page, Jekyll build, public-repository safety scan and Python tests.

## 2026-09-30 — Fix the newsletter redirect, 12 dead links and the unclickable "All films" link, add Movie structured data

- The newsletter form no longer sends new subscribers to the temporary GitHub Pages preview. Its `_next` value now uses the site URL helper, so it resolves to `/thanks/` on whichever domain the build targets.
- Fixed eleven dead `Read more →` links on `/reel/`. `_chronicle` entries carry their destination in front matter, but the Reel template read `entry.url` — a field Jekyll reserves for the document's own route, which shadows front matter and is never written because the collection has `output: false`. The key is now `link:` and the template reads it.
- Fixed the dead "second annual edition" link on `/about/`, which pointed at `/festival-flashbacks/`, a legacy route that was never built.
- Fixed the `← All films` back link, which was unclickable on the 38 film profiles that show a poster hero. The hero pulls itself up under the fixed navigation with a negative top margin, which assumes it is the first thing in the content flow — true on `/cinema/`, but on a film profile the back link sits above it, so the pull-up covered the link's descenders and swallowed every click aimed at it. The pull-up is now scoped to exclude film profiles; `/cinema/` renders pixel-identically.
- Every film profile now publishes `Movie` structured data — name, description, poster, year, runtime, director, cast, studio, country and (for documentaries) genre. The fields were already in the film records.
- Film profiles now use `og:type: video.movie` instead of `website`, share their own poster instead of the generic festival card, and no longer claim a 1200x630 image size for a portrait poster.
- Reel entries now use `og:type: article`.

### Housekeeping in the same pass

- Added a generated `/sitemap/` route linked from the footer, not primary navigation. Current routes come from Jekyll pages and collections; redirect aliases and legacy migrations are listed separately. Updated route inventory counts against the production-config build (176 HTML outputs, 157 indexable public routes).
- Added `AGENTS.md` at the repo root: where things live, the build and gate commands, the four traps that have already caused shipped bugs (the `entry.url` shadow, the `.cinema-hero` pull-up, the duplicated `.cinema-hero` block, `_films/` not declaring `layout:`), the pixel-diff verification method, and a map of which unused-looking CSS is deliberately reserved rather than dead.
- Commented the non-obvious decisions in place: why the newsletter `_next` must be `absolute_url`, why the Reel template reads `entry.link`, which of the two `.cinema-hero` blocks actually wins, which film records get the poster hero, and how the route index is generated.
- Audited all 1061 CSS rules against every markup, template and JS file. Found 62 rules referencing classes that appear nowhere. Most are reserved for planned or documented pages and were left alone and labelled; the genuine dead-code candidates are listed in `AGENTS.md` rather than deleted, because the automated pass that removed them also dropped all 10 `@keyframes` blocks and would have killed the animations.

## 2026-09-30 — Restore the /bff23/, /bff24/ and /bff2024/ compatibility redirects

- Added compatibility routes for the remaining old edition URLs: `/bff23/` and `/bff24/`, plus the older `/bff2024/` address documented in `docs/context/LEGACY-CONTENT-MIGRATION-QUEUE.md`.
- Each one is `robots: noindex, follow` and `sitemap: false`, like the existing `/bff25/` and `/bff26/` routes.
- Verified in a local Jekyll build that every stub emits a canonical link and a meta refresh to its `/23/`, `/24/` or `/26/` archive, and that none of them appears in `sitemap.xml`.

## 2026-09-30 — Restore the /bff26/ compatibility redirect

- Added the missing `/bff26/` compatibility route, so the old BFF'26 URL now redirects to the canonical `/26/` recap instead of a 404. `/bff25/` already did this.
- The route is `robots: noindex, follow` and `sitemap: false`, matching `/bff25/` and the other legacy routes.
- Verified with a local Jekyll build that the generated `/bff26/index.html` carries `<link rel="canonical" href="https://bitcoinfilmfest.com/26/">` and the `meta http-equiv="refresh"` to `/26/`.

## 2026-09-28 — Replace the seat image with 3D cinema seats on every page

- Every page now has three solid rows of CSS cinema seats in perspective. As you scroll you walk slowly toward the screen; rows you pass slide out under the bottom edge, and the room turns slightly with the mouse.
- The look matches the Seat Lab choices: large dark navy seats (#05121a) with a fine houndstooth upholstery and orange aisle step lights; phones show about three seats across.
- Applies to the shared layout and to the standalone BFF'26 press pages and press kit. The old seat image stays only as a fallback when JavaScript is off, and motion stops for visitors who ask for reduced motion.
- All settings are data attributes on the seat element, so they can be tuned without code changes.

## 2026-09-28 — Add Seat Lab prototype for scroll-driven cinema seats

- Added a hidden, noindexed prototype page at `/lab/seats/` with five switchable seat effects: aisle walk, take your seat, raked floor, parallax stack and image rows.
- Added three transparent seat-row images for the image-rows version and the script that renders them.
- Refined the chosen aisle walk: solid rows without audience, at most three rows on screen, eased scroll and pointer motion, and Walk/Look sliders for tuning.
- Seat backs lost the centre seam; added Size and Arms sliders, larger seats on phones, and a walk that never reveals new rows.
- Set the owner's chosen defaults (Look 35%, Walk 0.75 rows, Arms 0%) and added a Position slider for the rows' height.
- Added seat colour and upholstery pattern controls (presets or an uploaded image) and separate desktop/phone positions.
- Locked the chosen seat settings (including seat colour rgb(5, 18, 26)); added a pattern colour, a finer pattern scale and many more upholstery patterns.
- Locked the houndstooth upholstery and motion, restored seat and pattern colour pickers, removed versions B–E from the lab, and made the take-your-seat intro the tunable opening of the aisle walk.
- Dropped the take-your-seat intro and reopened every seat, motion and upholstery setting in the Tune panel, starting from the chosen values.
- Added Seat light and Aisle lights controls.
- The live site's shared seats were unchanged by the lab itself; the lab exists to pick a version before it replaces `cinema-seats.png`.

## 2026-09-26 — Add official web-sourced film visual assets batch 1

- Added Hooroo Jackson's official theatrical poster to Aimy in a Cage.
- Added KEO Films' official landscape promotional key art to Seeking Satoshi: The Mystery Bitcoin Creator.
- Recorded source attribution, source URLs, asset type, and accurate alt text in both film profiles.

## 2026-09-24 — Add locally archived official film visuals

- Added Bitcoin FilmFest-archived official poster/key art to Bitcoin and Friends, Dare to Dream: A Story From El Salvador, Revolución Bitcoin, and The Great Reset and the Rise of Bitcoin.
- Recorded source attribution, source URLs, asset type, and accurate alt text in each film profile.

## 2026-09-24 — Add official Banking on Bitcoin and The New Radical posters

- Added Banking on Bitcoin poster artwork from director Christopher Cannucciari's official portfolio.
- Added The New Radical festival poster directly embedded on Istic Illic Pictures' official film page.
- Recorded source URLs, credits, asset types, and descriptive alt text for both assets.

## 2026-09-23 — Add Seeding Bitcoin official documentary poster

- Added standalone poster art published in Bitcoin FilmFest's official Seeding Bitcoin announcement.
- Confirmed the documentary's Trezor Academy production credit and recorded source URL, asset type, and descriptive alt text.

## 2026-09-23 — Add Immutable Democracy official key art

- Added title-card key art directly mapped to Immutable Democracy on Simple Proof's official film page.
- Recorded the source URL, credit, asset type, and descriptive alt text.

## 2026-09-23 — Add official assets for Cryptopia, The End of Money and Life on Bitcoin

- Added the official Cryptopia theatrical poster from Cryptopia Film.
- Added the official Bitcoin: The End of Money as We Know It title plate from the film's official site.
- Added official Life on Bitcoin landscape promotional key art from SNS FiReFilms.
- Recorded source URLs, credits, asset types, and descriptive alt text for each asset.

## 2026-09-23 — Add Everyone Is Lying to You for Money official poster

- Added the official theatrical poster from the film's website.
- Recorded the source URL, credit, asset type, and descriptive alt text.

## 2026-09-23 — Add Hummingbird official landscape key art

- Added the official landscape key art for Hummingbird: The Bitcoin Jungle Story from the filmmaker's website.
- Recorded the source URL, credit, asset type, and descriptive alt text.

## 2026-09-23 — Add Crypto Castle artwork from the Bitcoin FilmFest 2026 archive

- Added the supplied Crypto Castle Ep. 02 official-selection artwork to The Crypto Castle profile.
- Recorded descriptive alt text, credit, and archive source information.

## 2026-09-23 — Add three posters from the Bitcoin FilmFest 2024 archive

- Added rights-cleared, standalone posters for Menger. Notes on the Margin, Gods of Their Own Religion and Searching for Satoshi: The Mysterious Disappearance of the Bitcoin Creator.
- Recorded poster credits from the supplied BFF24 archive material.
- Corrected the film-image front-matter schema for four previously added records so posters and stills render through the existing film layout.

## 2026-09-23 — Add official film assets batch 1 (web research + archive)

- Added official poster and 4 scene stills to The Rise and Rise of Bitcoin (from official bitcoindoc.com gallery).
- Added official HBO documentary poster to Money Electric: The Bitcoin Mystery (official press materials).
- Added official marketing poster to Finding Satoshi (Range Media Partners / Complex official source).
- All source credits, attribution, and detailed alt text recorded in each film profile.
- Assets sourced exclusively from official distributors, filmmaker websites, and verified press materials (no IMDb artwork, fan sites, or stock images).

## 2026-09-23 — Add Unbankable film poster from BFF25 archive

- Added official Unbankable poster (3x4 aspect ratio) from Bitcoin FilmFest 2025 media archive (Notion, Google Drive).
- Source credit and alt text recorded in the Unbankable film profile.

## 2026-09-23 — Add rights-cleared film visuals

- Added the clean Encode Productions poster to Death Athletic.
- Added official-trailer stills to Silk Road, Sovereign, The Gimp and the Hitman, and Money Electric: The Bitcoin Mystery.
- Added two additional Simple Proof stills to Immutable Democracy.
- Credits and source URLs are recorded in each film profile; all image files were validated as readable JPEGs before use.

## 2026-09-23 — Published film audit follow-up

- Added verified IMDb reference links to LifeHack, Money Electric: The Bitcoin Mystery, New Money, One Attempt Remaining, and The Great Reset and the Rise of Bitcoin.
- Added Daphne Qin Wu's cinematography credit to Aimy in a Cage and rendered the optional credit on film profiles.
- Rechecked the reported Death Athletic trailer mismatch against Encode Productions' YouTube oEmbed metadata; the existing trailer is the official Death Athletic trailer and was left unchanged.
- Verified: YAML parse across all 30 film files, default and GitHub Pages Jekyll builds, generated profile output, `git diff --check`, and the public-repository safety scan.

## 2026-09-23 — Restore the `/webmail/` compatibility route

- Added `/webmail/` as a redirect to the SmartHost webmail service at `https://webmail.bitcoinfilmfest.com/`, so the GitHub Pages website can keep the main domain while mail stays on SmartHost.
- Updated redirect metadata to support external destinations as well as internal legacy routes.
- Added a visible fallback link for browsers that do not follow the redirect automatically.

## 2026-09-22 — Netflix/IMDb-style film profile redesign

- Replaced the bare masthead + definition-list layout on film profiles with a dark cinema-lobby hero:
  - Full-bleed backdrop from the film's poster or first still (CSS `background-image`)
  - Poster inset (ticket stub style) when a poster exists
  - Title + type/year/status line + "ticket chips" for runtime, country, platform
  - Synopsis sits inside the hero for immediate context
- Added a horizontal cast rail (Netflix/IMDb pattern) with scroll-snap, hover states, and custom scrollbar when `cast` data exists
- All hero sections use the locked design system tokens (room/screen/ink/accent colors, Syne Mono/Courier Prime, spacing scale, easing)
- Backward-compatible fallback: films without poster or stills render the original `page-masthead` layout unchanged
- Section labels restyled with display font, uppercase, tracking — consistent with edition pages
- Content sections (stills, meta, awards, screenings, trailer, links, sources) now centered at `--content-max` with `--frame-side` padding for consistent measure
- Verified: Jekyll build (default + GitHub Pages configs), YAML parse across all 30 film files, public-repo safety scan, `git diff --check`

## 2026-09-22 — Widen Long Document content area to 90vw

- Increased `--content-max` from `74rem` to `90vw` in `tokens.css`. The inner content area (`.inner` inside `.screen-canvas`) now spans ~80% of the viewport instead of capping at ~1184px.
- Reading column still respects `--prose-max: 68ch` for legibility; the extra width flows into the side columns used by `.breakout` (full-width media/tables) and `.rail-note` (TOC, pull quotes, callouts).
- Verified local build (100 pages, no errors).

## 2026-09-22 — Long Document layout: breakout media + side-rail notes

- Extended `.reel-entry`, `.newsletter`, and `.page-content` (the "Long Document" page family per `design.md`) into a three-column grid: a centered reading column at `--prose-max`, with real side columns instead of bare padding.
- Added `.breakout` — lets embeds, images, tables, or quotes span the full screen width as a section break.
- Added `.rail-note` (and `.rail-note--left`) — puts a table of contents, pull quote, or short callout in the freed-up side margin. `.rail-note.toc` is sticky.
- Collapses to a single stacked column below 64rem; unaffected page families (cinema hub, edition pages, homepage) are untouched.
- Retrofitted the podcast/interview Reel article to use a sticky `.rail-note.toc` table of contents and `.breakout` on all six video embeds; also corrected its publish date, which had been set a year ahead.
- Verified with a local Jekyll build (100 pages, no errors) and manual inspection of generated output for the reel article, `_layouts/reel.html`, and an unrelated `page-content` page (`thanks.md`) to confirm no regression.

## 2026-09-22 — Add podcast/interview roundup to Reel

- Added `site/_reel/bitcoin-cinema-podcast-conversations.md`, a Reel article rounding up podcast and interview appearances by Bitcoin cinema filmmakers.
- Six embedded via the site's existing YouTube-nocookie iframe pattern (Dare to Dream, Stranded/Dirty Coin, Cryptopia, A Sly Roundabout Way, Bitcoin and Friends, Death Athletic); the rest linked out to the original episode.
- Sourced from the private Notion research table "Episodes with creators, filmmakers, producers" (21 rows, 20 unique episode URLs); only public episode links and public guest/show names were used, no private notes.

## 2026-09-22 — Enrich all 30 cinema catalogue profiles

- Expanded every film profile in `site/_films/` (all 30 records, including Dirty Coin) with fresh public research: complete writer/producer/executive-producer credits, verified cast and interview participants, production company/country/runtime, distribution and watch availability, awards, and festival/screening history.
- Added new optional front-matter fields — `writer`, `producer`, `executive_producer`, `awards`, `screenings`, `official_links`, and `stills[].alt` — and rendered them on the film layout (`site/_layouts/film.html`) with matching styling in `cinema-frame.css`. All fields are optional and backward-compatible with existing records.
- Corrected the Dirty Coin runtime from 70 to 69 minutes against the official film site and IMDb, and added an official poster and promotional still with source credit.
- Added one new official poster for God Bless Bitcoin with source credit.
- Preserved The Bitcoin Executor's director-authoritative corrections (Amari Cheatom as lead, exact logline/synopsis, no BFF'26 reference, no implied premiere) and every film's existing `trailer`/`bff_screening` values.
- Verified with a local Jekyll build (both default and GitHub Pages configs), a front-matter YAML parse across all 30 files, and the public-repository safety scan.

## 2026-09-22 — Correct The Bitcoin Executor profile

- Replaced the cinema profile poster with the director-supplied artwork and corrected the lead actor to Amari Cheatom.
- Added the director-supplied logline and short synopsis.
- Removed the BFF'26 field from the individual film page so the public profile does not imply that the film has already premiered.

## 2026-09-22 — Embed film trailers on cinema profiles

- Replaced the plain YouTube trailer link on film profiles with a responsive, lazy-loaded privacy-enhanced YouTube embed.
- Supports both `youtube.com/watch?v=` and `youtu.be/` trailer URLs, with an accessible iframe title and a fallback link for visitors who cannot load the embed.
- Keeps trailer playback user-initiated and uses YouTube's privacy-enhanced embed domain.

## 2026-09-19 — Restore two public-safe old-export Reel articles

- Added the archived Bitcoin News / Mr. Rabbit interview announcement at `/reel/bitcoin-news-chatting-with-mr-rabbit/`.
- Added the archived `Unique Bitcoin Ads` editorial at `/reel/unique-bitcoin-video-ads/`, removing the expired submission CTA.
- Held the BFF24/BFF25 official-selection pieces because they duplicate the edition pages and their poster imagery needs per-title rights review.

## 2026-09-19 — Integrated the 30-film cinema catalogue

- Added verified poster/still metadata and 30 local cinema image assets across all 30 film records, with poster/stills rendering in the cinema row and film detail layout.
- Kept uncleared IMDb/TMDB/broadcaster imagery in owner-review notes rather than publishing it as cleared media; no private research data was added.
- Merged PR #19 after resolving the current-main conflict in the Bitcoiners BFF'24 source link.

## 2026-09-18 — Fixed 6 small dead internal links

- Corrected stale BFF edition links to `/24/` and `/26/`, removed two source links with no real target, and redirected the cinema-digest and laurels references to existing routes.
- Kept the fixes scoped to existing content; no new navigation or homepage links added.

## 2026-09-18 — Real `/gallery/` page fixes the BFF’26 dead link

- Added `site/gallery.md` (`/gallery/`), a photo grid grouped by BFF’23/’24/’25 using the existing `.photo-row` component and specific alt descriptions for all 51 photos.
- Reuses the existing `26/26-assets/photos/` files directly; the pre-existing `/gallery/` links on `26.md` now resolve. No homepage or primary-navigation link added.

## 2026-09-18 — Fixed the dead `/press-and-media/` link

- Added `site/press-and-media.md` (`/press-and-media/`) as a press contact and coverage hub linking to the BFF'26 press room, `/presskit/`, and verified past media coverage.
- No homepage or primary-navigation link added; the existing references now resolve instead of returning 404.

## 2026-09-18 — Fixed dead /sponsor/ link with a Friends-of-BFF stub page

- Added `site/sponsor.md` (`/sponsor/`, `screen: paper`, `join.md`-style layout) explaining the Friends-of-BFF tiers and contact path; added the route to `_data/sitemap.json`'s builder-only inventory.
- No nav or homepage links added; the existing `/sponsor/` CTAs on `/26/` now resolve instead of returning 404.

## 2026-09-19 — Correct BFF23 dates, attendance, and contact email

- Corrected the BFF23 retrospective to 24–25 March 2023, eight screenings, and approximately 120 BFF23 viewers; the roughly 300-person figure is now explicitly scoped to BFF23 together with Weekend Kapitalizmu.
- Updated the public contact email from `hello@bitcoinfilmfest.com` to `info@bitcoinfilmfest.com`.

## 2026-09-18 — Two new Reel posts: 2023 history and BFF25 cinema retrospective

- Published "Our History Begins in 2023" at `/reel/our-history-begins-2023/`, a fact-checked retrospective on BFF23 Warsaw and the BFF Mini Lisboa activation, rewritten from a private source with owner-authorized reuse and no unsupported attendance/programme claims.
- Published "Bitcoin FilmFest 2025: Kino Poza Schematami" (Polish) at `/reel/bff25-kino-poza-schematami/`, a retrospective on the BFF25 cinema programme (generative-cinema block, upcoming-productions block, The PoWies, the pitching contest, and the Revolución Bitcoin / Unbankable / Hotel Bitcoin screenings), reframed in past tense with the canonical `/25/` link and current social URLs.
- Both entries carry `category: articles` with no `archived` flag, so they render under the Reel page's Posts section as the first new writing since the archive migration.

## 2026-09-18 — Reel Chronicle, Posts, and Archive structure

- Reordered `/reel/` into Chronicle, Posts, and Archive sections, with in-page navigation matching the new anchors.
- Split fresh Reel entries from archived entries and added a clean empty state for Posts until new writing is published.
- Combined interviews, articles, and newsletters into one newest-first Archive list with visible category labels; newsletters no longer have a separate section.

## 2026-09-18 — Reel/newsletter migration finalized

- Completed the unified Reel migration: 10 prior interviews/articles and 13 Bitcoin Cinema Digest issues now live in `site/_reel/`, for 23 archived entries and 23 detail routes.
- Removed the separate `_newsletters` collection. Editorial type is carried by the shared `category` taxonomy, and the former Summer 2024 issue is included with the 12 remaining migrated newsletters.
- Verified the Windows Jekyll build, real body content on representative newsletter and interview/article routes, and the Chronicle → Posts → Archive order on `/reel/`.
- Removed a stale WordPress CDN migration note from the About source so the clean generated output contains no old upload-path markers.

## 2026-09-18 — Press kit and BFF'26 press room restored

- Added `/presskit/`, preserving the verified local branding book with BFF logos, rabbit mark, posters, laurels, SVG/PDF vector assets, colour palette, and Syne Mono/Courier Prime specimens.
- Linked the press kit from Storyboard, the BFF'26 Press Kit section, and the restored press-room pages.
- Reconstructed `/26/press/` from the local BFF26 guest-page source: 34 static EN/PL hub, info-base and article pages, with local project-relative asset links and the current presskit destination.
- Replaced the old BFF'26 press/gallery/laurels links with local routes or the existing BFF'25 photo archive; no private source notes or FTP tooling were copied.
- Updated the route map and sitemap inventory to 101 generated / 89 public-indexable routes.

## 2026-09-18 — README rewritten as marketing-first project intro

- Rewrote the root `README.md`: opens with the "heart of the Bitcoin Cinema industry" / unfiat-the-culture mission instead of a plain code description, then keeps the practical content-editing table and technical/build documentation below it.
- No website source, layout, or data changes — documentation only.

## 2026-09-18 — SEO and AI-discovery audit fixes

- Excluded the 11 legacy redirect stub pages (old interview/newsletter URLs, `/bff25/`) from `sitemap.xml` via `sitemap: false`, matching their existing `robots: noindex`. They no longer appear in the public sitemap.
- Added a unique `description` front-matter field to all 30 film pages and 7 company pages (derived from each entry's `synopsis`/`bitcoin_angle`), so search results and social previews no longer show the same site-wide description on every film/company page.
- Added `site/llms.txt`, a plain-language site summary and key-page index for AI agents and LLM crawlers, alongside the existing `robots.txt` and `sitemap.xml`.
- Verified via a local Jekyll build: sitemap entry count dropped as expected, film/company meta descriptions are now unique, `/llms.txt` renders correctly.

## 2026-09-18 — Custom domain cutover to bitcoinfilmfest.com

- Set `bitcoinfilmfest.com` as the GitHub Pages custom domain and added the repository `CNAME` file.
- Switched DNS: apex `A`/`AAAA` records now point at GitHub Pages; the previous website IP moved to `mail.bitcoinfilmfest.com`, and `MX`/`ftp` were repointed accordingly so mail and FTP keep working. Full pre-change zone backed up locally before any edit.
- Switched the deploy workflow to build with only `_config.yml`, so canonical/OG/sitemap URLs now render as `https://bitcoinfilmfest.com` instead of the temporary Pages preview.
- Next: wait for DNS propagation and GitHub's certificate, then enable Enforce HTTPS and verify the live domain per `DOMAIN-SEO-CUTOVER.md`.

## 2026-09-16 — Reel archive migration and public-media boundary

- Added exactly 10 public-safe legacy interviews, guest posts, and an event report to the unified `/reel/` archive, with the original routes retained as noindex compatibility redirects.
- Removed unreconciled WordPress and `/media/` image hotlinks from every Reel entry instead of publishing unverified image assets; the text remains available while local rights-cleared derivatives are absent.
- Kept `/25/` as the canonical BFF'25 route and changed the migrated Luke Willms links to point there rather than to the redirect-only `/bff25/` route.

## 2026-09-16 — Next ten public cinema profiles

- Added ten new public Bitcoin Cinema film profiles: Aimy in a Cage, New Money, What the F*ck Is My Password?!, LifeHack, Bitcoin Heist, Immutable Democracy, Unbankable, Death Athletic: A Dissident Architecture, The 1Up Fever, and God Bless Bitcoin.
- Profiles use public sources only and add no private data or media.

## 2026-09-16 — Archive visual and photo-loading pass

- Rebalanced archive/current edition composition with a stronger BFF'27 hero mark treatment and a deliberately asymmetric BFF'24 selection lead.
- Kept the complete BFF'23 (554 frames) and BFF'25 (152 frames) public albums, but moved them behind native disclosure controls so the first view stays focused while every image remains lazy-loaded.
- Fixed BFF'27 archive-accent color resolution and preserved the shared cinema shell, fixed seats, responsive grids, focus styles, and reduced-motion behavior.
- Verified the Jekyll build, edition validators, local asset loading, keyboard focus, mobile widths, and album toggles.

## 2026-09-15 — Public documentation and repository cleanup

- Reworked the root README into a branded guide for collaborators and future builders.
- Added the public-repository safety review and documented what must stay outside Git.
- Documented the cinema design system, the CSS/JavaScript split, and the FormSubmit subscription adapter.
- Added the repository description, homepage, and discovery topics on GitHub.
- Added a pull-request check that requires a dated changelog entry when website source changes.

## 2026-09-15 — FormSubmit subscription

- Connected the shared footer form on every route to FormSubmit AJAX.
- Added the `/thanks/` confirmation page, honeypot field, and cache-busting for the subscription script.
- Signups are forwarded to `mails@bitcoinfilmfest.com`; this is notification delivery, not a subscriber database.

## 2026-08-29 — GitHub Pages launch

- Published the Jekyll site through GitHub Actions and GitHub Pages.
- Established the shared cinema shell, navigation, footer, design tokens, and public builder documentation.

## How to add an entry

Add the newest date at the top, using plain language:

\`\`\`markdown
## YYYY-MM-DD — Short change title

- What visitors or collaborators can now do.
- What route, component, or workflow changed.
- What was verified, if the change involved a build or deployment.
\`\`\`

For detailed test output, blockers, and implementation history, use `BUILD-LOG.md` and the Git commit or pull request.
