# Changelog

## [1.0.0] - Unreleased

### Changed (club design pass)

- Multi-sport sample: cycling, running and boxing pages, a combined weekly timetable, coaches and volunteers, a visit page and a taster booking form; the retired Gym theme's timetable, classes and beginners content now live here. `/rides/` moved to `/cycling/` with a redirect.
- One primary action, "Book a free taster", in the bar, the hero, the featured membership and the closing call.
- New palette: club cobalt on white and on night-track navy, a flame call to action, and a colour per sport (teal, flame, violet) shown beside the sport's name, gated at AAA.
- Golden-ratio tokens for spacing, type, the reading measure (41.5rem) and the wide column (67.15rem).
- New optional keys, each with the earlier output as fallback: `sport` (JSON-LD, `Cycling` when unset) and `footer_sports` (multi-sport footer columns).

### Changed (gallery reshape)

- Renamed from Cycling to Club: one sports club theme for cycling, running, boxing and other sports. The old /cycling/ paths redirect here. The sample content is still a cycling club until the club design pass.

### Changed (design pass)

- A club bar with five section links and a "Join the club" action, and link columns in the footer, each behind its own front-matter key.
- The home video is now 1920x1080 from cloudcdn.pro, as AV1 WebM and H.264 MP4 with a WebP poster, in place of a 960x540 file at 0.36 Mbit/s that blurred when stretched. It also stays still for `prefers-reduced-data`, pauses off screen and dims to 72 percent behind a text scrim.
- New sample pages: ride calendar with pace grades, membership tiers, safety, kit list, news and results, sponsors and contact.
- The sample club is now Vellane Cycling Club, a fictional name.
- Tarmac and hi-vis tokens, pill buttons, bento tiles and a transform-only scroll reveal behind `prefers-reduced-motion`.
- Banner photographs moved to cloudcdn.pro (`banner_url`); the theme ships no media of its own.

### Added

- A site-tier theme for a cycling and training club, with seven sample pages and a 404 in English.
- A background video at 960x540 (604 KiB), started after the page loads, never for reduced motion or Save-Data, and paused by a 44px button.
- Banner photographs as 800 and 1600 pixel WebP files.
- The gallery's three-state mode control and dark tokens.

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded.
- The layouts take the club name, crest, social card, JSON-LD facts, footer note and video paths from front matter, with a text wordmark when there is no crest image. The home page cards moved into the page body.
