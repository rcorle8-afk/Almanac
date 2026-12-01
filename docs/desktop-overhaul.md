# Desktop overhaul: the plan

Status: **planned, nothing built.** Written Nov 20, 2026 from Ryan's brief: the pages were designed for phones, a computer user is hard put to find their way round, and someone who wanted to host a game took ten seconds to find out how. The goals are accessibility, ease of use, and continuity across pages. Phones keep what they have.

## What is wrong today

Measured on the current layout in a 1440×900 window (Ryan's screenshots at 1920 wide show the same, with more empty space):

- **Home is three 378px columns.** "Host a game on this screen" is a 64px row in 15px text, third in the middle column, under the join form, drawn like every other row. Nothing says it is one of the two things people come to the page to do.
- **Every other page is one 480px column** (`.narrowPage`, shared by 17 files): a third of a 1440 window and a quarter of a 1920 one. The marketplace is 11.3 screens tall, achievements 5.3, the locker 2.9, a group page 2.1.
- **Navigation changes from page to page.** Home has no bar on a wide window. Every other page has the phone's tab bar pinned to the bottom of the monitor, plus its own one to three links at the top: the locker offers Marketplace and Profile, Academia offers Locker room and Profile, the leaderboard offers none.
- **The stylesheet is phone-first all the way down:** five `min-width` rules in 5,700 lines, and 65 rules that set text at 12px or smaller.

## How we'll know it worked

1. **Host a game** is on screen without scrolling in a 1280×720 window on the home page, and one click away from every page outside a table. Test it on someone who has never seen the app: under three seconds.
2. No public page is a single 480px column in a window 1024px wide or more.
3. Navigation sits in the same place, with the same items, on every page outside a table.
4. At 1440×900 no page scrolls more than about two screens, long lists and the full marketplace grid excepted.
5. Every public page passes WCAG 2.1 AA: keyboard only, a screen reader, and 200% zoom.
6. At 375px wide every page looks as it does today, except where this plan says otherwise.

## One frame for every page

From 1024px wide (the width the menu already switches at), every page outside a table sits in the same frame. Below that, the phone layout stays as it is.

**Top bar**, the same on every page:

- left: the ALMANAC wordmark, always a link home
- middle: **Play · Social · Customization**, the same three sections as the phone's bar, the current one marked
- right: **Join a game** (to the code field on home) and **Host a game** (the one filled button on the bar, straight to `/host`), then coins, the bell and the avatar, which opens a menu: Profile, Games, Achievements, Sign out, and the team pages for those who have them. A guest sees **Sign in** there instead, which opens the sign-in dialog on whatever page they're on (the host screen's dialog, reused), rather than sending them to the Play screen's box.

The phone's bottom bar is the same component below 1024px. A wide window never shows both.

**Section row**, under the top bar on pages inside a section, replacing each page's own links:

- Customization: Locker room · Marketplace · Academia · Achievements
- Social: Overview · Leaderboard, and a trail on deeper pages (Social › FinTech Club)
- Account: Profile · Games · Achievements (Profile › Games › a game)

**Three layouts**, and no others:

| Layout | Width | For |
|---|---|---|
| Single | 720px | forms, a sign-in wall, an error, a short page |
| Split | a 340px side panel and a main column, 1200px in all | a subject and its detail: the locker, a profile, a group |
| Wide | 1200px grid or table | the marketplace, achievements, leaderboards, game history |

A split page is one piece of markup: on a phone the side panel stacks on top of the main column, which is how those pages read today.

**Type and spacing.** On a computer, body text is 15–16px and nothing a person has to read is under 13px. Panels, headings and buttons come from the same few classes on every page, and each page's title sits in the same place.

**Tables are outside the frame.** The phone's game view (`/play`) and the host screen (`/host`) keep no navigation, as now, so a stray click can't take anyone out of a round.

## Home on a computer

One page instead of three columns.

1. **First row, two cards of equal weight.** *Join a game*: the room code (focused when the page opens), your name, Join. *Host a game*: one line ("This screen shows the game. Players join from their phones.") and a Host a game button. A room link (`/?room=CODE`) still lands here with the code filled in.
2. **Beside or under them**, a guest gets one quiet line with Sign in; a signed-in player gets their card: avatar, name card, coins and the level bar.
3. **Second row, a look at the rest:** the leaderboard's podium, your groups, your friends (requests first), and your look with links to the locker and marketplace. Each links to its full page.
4. **A reserved place.** When the open table and the live game come back they take a card each in the first row, so switching them on needs no redesign.

Social and Customization stop being columns of home and become pages of their own, at the addresses they already have (`/#social`, `/#customization`): on a wide window the menu shows the screen the address names, at full width, instead of all three side by side.

## Page by page

| Page | In a 1440 window today | On a computer | On a phone |
|---|---|---|---|
| `/` home | three 378px columns; Host is a row under the join form | Join and Host side by side, then a look at Social and Customization | the three swiped screens stay; Host becomes a button on Play |
| Social (`/#social`, `/#friends`) | one column of home, Groups and Friends behind tabs | one page: the leaderboard and you on the left, Groups and Friends side by side, no tabs | as now |
| `/leaderboard` | 480px, Groups and Players behind a tab | the two boards side by side, your place under each | as now |
| `/g/:id` group | 480px, four panels stacked, 2.1 screens | split: shield, name, bio and Invite players on the left; Members on the right; Customize and Manage in the side panel for the owner | as now |
| `/g/:id?invite=` signed out | 480px | single: the group card and the sign-in | as now |
| `/u/:id` player | 480px | split, the same shape as your own profile, read only | as now |
| `/profile` | 480px, 1.4 screens | split: you on the left (avatar, name card, level, coins, bio, handle, notifications, sign out); your record on the right (stats, badges, recent games as a table) | as now |
| `/profile/games` | 480px list | wide: a table (date, room, players, place, points, coins, XP) under month headings | as now |
| `/profile/games/:id` | 480px | split: the table of players on the left; rounds and your trades on the right | as now |
| `/profile/achievements` | 480px, 5.3 screens | wide: a grid three across, each achievement a card with its tiers in a row | as now |
| `/locker` | 480px, 2.9 screens, the preview collapsing as you scroll | split: the preview (exactly what others see) stays put on the left; slots and a six-across grid on the right | as now |
| `/shop` | 480px, 11.3 screens, eleven tabs in a scrolling strip | split: you and your coins on the left; categories in one row that fits, cards four or five across | as now |
| `/academia` | 480px, 1.5 screens | wide: the level track and the star track side by side, the next milestone called out above | as now |
| Customization (`/#customization`) | one column of home | opens the locker, with the section row leading to the other three; the hub's avatar, coins and level bar are the side panel all four share | as now |
| `/host` lobby | already wide | a check that the first screen says what to do next (the code, the QR, Start), and a way back home from the lobby only | n/a |
| `/play` | the phone layout, 480px | stage 4, if wanted: the market in the middle, the order ticket and your position beside it, keys for price, size, buy and sell | as now |
| `/open`, `/live` | hidden since Dec 1, 2026 | take the split layout when they come back: the way in and the countdown on the left, the boards on the right | as now |
| `/admin/*` (team) | two wide, two narrow | all four in the frame under a Team section row | as now |

Signed-out walls ("Sign in to see your profile") and error pages become a single-layout card with the button on it, not a line of text in a column.

## Phones

The brief allows turning phone pages into scrolling pages where that is reasonable. The recommendation is to change very little:

- Keep the three swiped screens of the menu. They shipped on Nov 11 and suit a thumb.
- Make **Host a game** a button on the Play screen, under Join, not a row in a list. It is the same fix as the desktop's, and the only phone change in stage 1.
- Every split page stacks into one scrolling page in a fixed order (subject first, then detail), which is what those pages already are.
- Between 768 and 1023px (a tablet, a small window) the phone layout stays, with the column allowed to reach 640px.

## Accessibility

The bar is WCAG 2.1 AA. What the code shows today: a global focus ring exists, pages use `<main>`, the menu bar is a labelled `<nav>`, reduced motion is honoured, and muted text (`#8b97a8` on black) is about 7:1, well clear of the 4.5:1 it needs. What is missing or unchecked:

- **Keyboard.** A "Skip to content" link first in the tab order; tab order that follows the layout once pages have two columns; arrow keys on every tab row (the menu bar has them); the avatar menu and the bell usable without a mouse, closing on Escape with focus returned.
- **Structure.** One `<h1>` per page and headings in order; `<header>`, `<nav>`, `<main>` on every page from the frame; `aria-current="page"` on the top bar and section row.
- **Text.** Nothing readable under 13px on a computer; every page usable at 200% zoom and at 320px wide without scrolling sideways.
- **Colour.** Check the pairs not yet measured: blue on raised panels, disabled buttons, the rarity colours and each banner's ink. Buy and sell, rarity and status already carry a word beside the colour; keep it that way.
- **Targets.** 44px on touch, at least 24px with a mouse.
- **Forms and messages.** Every field has a visible label; an error is tied to its field and announced (`role="alert"`), the join form's first.
- **Motion.** Calm routes and reduced motion stay as they are.
- **The check.** Each stage ends with a keyboard-only pass and a screen-reader pass (NVDA on Windows, VoiceOver on an iPhone) over the pages it touched.

## Stages

Each stage is a deploy of its own. A page that hasn't had its turn still gets the new top bar and sits in its 480px column until its stage, so nothing is ever half broken.

| Stage | What | Size | Done when |
|---|---|---|---|
| 0 | Host a game becomes a button beside Join on the current home page, on a computer and on a phone | an hour | Host is on screen at 1280×720 |
| 1 | The frame (top bar, section row, three layouts, skip link, landmarks) and the new home | medium | targets 1 and 3 hold; phones unchanged |
| 2 | Social, leaderboard, group, player, profile, game history and game log | large | none of them is a 480px column |
| 3 | Locker, marketplace, Academia and achievements, with the shared side panel | large | the marketplace is under three screens; target 4 holds |
| 4 | Tables: the host lobby check; the desktop player view if wanted; the open table and live game in the frame when they return | medium to large | decided with Ryan |
| 5 | Team pages in the frame; dead CSS removed; the full accessibility check | small | target 5 holds on every page |

## How it gets built

- **One new component, `PageFrame`** (`client/src/components/PageFrame.tsx`): the top bar, the section row, the page title and one of the three layouts. `MenuBar` becomes its phone half. `main.tsx` already wraps every page outside a table, which is where the frame goes.
- **CSS:** three layout classes and the bar, behind `@media (min-width: 1024px)`. The stylesheet is one module where same-named rules merge silently, so every new class is grepped for first and the frame's classes share a prefix.
- **The menu** (`Menu.tsx`): from 1024px it renders the one screen the address names. The three-column rule goes.
- **No new routes, no new dependencies, no UI framework** (the spec's rule). Addresses don't change, so no link, QR code or notification breaks.
- **Checks each stage:** screenshots of every touched page at 375, 1280 and 1920 wide, before and after; the keyboard and screen-reader pass; the server tests, which don't change.
- **Risk:** a phone regression from a shared class. The 375px screenshots are the guard.

## Decisions for Ryan

1. **Top bar or a rail down the left?** Recommended: top bar. Three sections don't fill a rail, a bar leaves the width for two-column pages, and it reads as the phone's bar moved to the top.
2. **Phones: keep the three swiped screens, or one scrolling page?** Recommended: keep them, and change only the Host button.
3. **Does home show a look at Social and Customization, or only Join and Host?** Recommended: show it, small, so the page isn't empty and a guest sees what signing in gets them.
4. **A desktop player view at `/play`?** Recommended: yes, after stages 1 to 3. At a club meeting some people will join from a laptop.
5. **Does Customization open the locker directly on a computer?** Recommended: yes. The hub is an avatar and four links, which the side panel and section row already give.
6. **Stage 0 now?** It is small enough to go out before the frame exists.
