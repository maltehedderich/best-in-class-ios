---
type: source
id: ux-website
title: "Your App's Website"
book: ux
pages: [999, 1010]
frameworks: []
ingested: 2026-11-30
---

# Your App's Website

Raw text: [raw/chapters/ux-website.md](../raw/chapters/ux-website.md) · Digest: [meta/digests/ux-website.json](../meta/digests/ux-website.json)

## Summary

A website is often the first contact people have with an iOS app, so it should carry the app's voice and give visitors what they need to act. The chapter covers four building blocks: a site tone that matches the app, a press kit for journalists, a site association JSON file plus the Associated Domains capability that routes links and shared credentials into the app, and Open Graph meta tags for rich link previews. Its tips add Apple's free marketing tools and the Smart Banner meta tag. It assumes the reader controls a website's HTML head and can host a file on the site's server; there is no Swift code, only JSON and HTML samples.

## Three Key Takeaways

1. For many people the website is the first encounter with the app. [@ux-website p.1010]
2. State the problem the app solves and make its value easy to grasp. [@ux-website p.1010]
3. Use Apple's own mechanisms to send visitors straight into the app. [@ux-website p.1010]

## Section map

| Section | Page |
|---|---|
| [Your App's Voice](../raw/chapters/ux-website.md#p1000) | 1000 |
| [The Press Kit](../raw/chapters/ux-website.md#p1002) | 1002 |
| [The App Site Association File](../raw/chapters/ux-website.md#p1004) | 1004 |
| [Open Graph Tags](../raw/chapters/ux-website.md#p1006) | 1006 |
| [Tips](../raw/chapters/ux-website.md#p1008) | 1008 |
| › [Apple's Marketing Materials](../raw/chapters/ux-website.md#p1008) | 1008 |
| › [Include a Smart Banner](../raw/chapters/ux-website.md#p1009) | 1009 |
| [Three Key Takeaways](../raw/chapters/ux-website.md#p1010) | 1010 |

## Notes

- The chapter never names the site association file or says where on the server to host it; it only calls it a simple `.json` file. [@ux-website pp.1004-1005]
- The key list prints `details[appid]`, while the JSON samples spell the key `appID`. The samples also use two different team-ID placeholders (`DJGHSDJGH24` on p.1005, `HSDJGH24` on p.1006). [@ux-website pp.1005-1006]
- The Open Graph samples write the tags with a `name` attribute, as printed. [@ux-website p.1007]
- The text says paths can exclude parts of the site but shows no example of how. [@ux-website p.1005]

## Derived pages

<!-- generated:derived -->
- [The app's website](../wiki/app-website.md) (updated) · topic · pp.999-1004, pp.1006-1010
- [Universal Links and the site association file](../wiki/universal-links.md) (updated) · topic · pp.1004-1006
- [Choose and build a deep-link strategy](../wiki/deep-linking.md) (updated) · playbook · pp.1004-1006
<!-- /generated:derived -->
