# writethen.org

The website of [WriteThen](https://github.com/Oele/writethen), a word processor that works like WriteNow for the
classic Macintosh.

A static site built with [Zola](https://www.getzola.org/) and published on GitHub Pages by
`.github/workflows/pages.yml`. No JavaScript, no cookies, no trackers, no third-party requests: the fonts (Gelasio and
Schibsted Grotesk, SIL Open Font License) are served from `static/fonts/`.

```sh
tag=$(gh release view -R Oele/writethen --json tagName --jq .tagName)   # the latest release, which the download page links to
git clone --depth 1 --branch "$tag" https://github.com/Oele/writethen _writethen
python3 scripts/import-writethen.py _writethen   # the feature list, the pictures and the icon
zola serve                                                         # http://127.0.0.1:1111, rebuilt on every change
```

## Languages

English is at `/`, Dutch at `/nl/`. A page is `content/NAME.md` with its Dutch twin `content/NAME.nl.md`; the words of the
menu, the footer and the tables are in `config.toml` under `extra.text`. Change both languages together. The feature list
itself comes from WriteThen in English.

## Rules for what the site says

- Every claim about WriteThen is checked by its own agent before it goes live.
- WriteThen's [ground rules](https://github.com/Oele/writethen/blob/main/docs/ground-rules.md) hold here too: nothing from
  the original WriteNow, no screenshots of it, and no suggestion of a connection with its makers.
- The numbers on the Features page are counted at build time and never written down by hand.
- No host names, addresses or personal data.

## Licence

Apache License 2.0, see `LICENSE`. The fonts keep their own licence (`static/fonts/LICENSE-*.txt`).
