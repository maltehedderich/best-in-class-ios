---
type: topic
title: The app's website
summary: "Match the site to the app's voice, add a press kit with unedited assets, set Open Graph tags for link previews and add a Smart Banner."
aliases: [press kit, Open Graph tags, "og:title", "og:image", "og:video", Smart Banner, apple-itunes-app, marketing website, rich link preview]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-website pp.999-1004, ux-website pp.1006-1010]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# The app's website

People usually reach an app through the App Store, and very often through the app's website first. The book calls the site the app's front door: people may pass through it once, but it always leaves a first impression [@ux-website p.999; @ux-website p.1010]. Beyond being responsive, usable and easy to navigate, the site should carry the app's voice, help the press and send visitors into the app [@ux-website p.999; @ux-website p.1010]. Links that open the app from the site (the site association file and Associated Domains) are on [Universal Links and the site association file](universal-links.md).

## Rules

- Match the site's tone and feel to the app's voice, as the app's interface and copy already do ([App voice](app-voice.md)). [@ux-website p.1000]
- If the site's tone differs from the app's (a playful, colorful site for a businesslike app) → change the site. It sets expectations the app cannot meet. [@ux-website p.1000]
- Explain the problem the app solves, and make its value easy to understand. [@ux-website p.1010]
- If you are an indie developer → put a press kit on the site. If you are a large company → make your comms or PR team easy to reach. [@ux-website p.1002]
- Keep the press kit to the point: concrete facts about what the app does, who it is for, the main problem it solves and its novel features, not a marketing pitch. [@ux-website p.1003]
- Offer plain, unedited screenshots for every platform you support. Journalists prefer them to screenshots in device frames, which they like to make themselves. A framed "hero" image can come in addition. [@ux-website p.1003]
- Add Open Graph tags to the site's `<head>`, so shared links show a rich preview with an eye-catching image and headline. [@ux-website pp.1006-1007]
- Put the tag values in the page source. Generating a rich link does not run JavaScript, so tags created dynamically are missed. [@ux-website p.1007]
- Provide both an icon and `og:image`. The image replaces the icon, but Messages sometimes prefers the icon, for example on a poor network. [@ux-website p.1007]
- For `og:video`, use a file iOS can play natively, or a YouTube URL: YouTube is the only video network that works otherwise. [@ux-website p.1007]
- Add a Smart Banner, so the site shows a banner at the top that links straight to the App Store listing. It is one meta tag with the app's identifier. [@ux-website p.1009]
- If you need marketing material in a hurry → use Apple's free marketing tools (tools.applemediaservices.com) for QR codes, app icon assets and more. [@ux-website p.1008]

## How it works

The site sets expectations before anyone installs the app. Up Ahead, a playful countdown app with bright colors and rounded corners, has a simple site that matches it; clicking the page even toggles the background color. Things 3 sits between "this will make you productive" and "this is not Google Docs", because it sells to consumers, not to teams. [@ux-website pp.1000-1002]

A press kit that is easy to find gets broader coverage and gives journalists context fast, with less back and forth [@ux-website p.1002]. Several journalists named the author's Spend Stack press kit a good example. Its sections, in order: the "What", core features, media assets, video trailers, pricing, original release date, availability and a short "About Us" [@ux-website p.1003]. Its Media section offers the logo and a grid of unframed screenshots for download [@ux-website p.1004].

The Open Graph tags the book lists [@ux-website pp.1007-1008]:

| Tag | Purpose |
|---|---|
| `og:title` | The headline of the preview |
| `<link rel="icon">` | The icon. Previews derive it from a favicon or Apple touch icon; without one, add this link |
| `og:image` | The image; replaces the icon when present |
| `og:video` | A video, as a playable file or a YouTube URL |
| `og:url` | The canonical URL; usually part of the share action on iOS anyway |
| `og:audio` | An audio file to go with the link |
| `og:description` | One or two sentences |
| `og:determiner` | The word before the title in a sentence: a, an, the, "" or auto; default "" |
| `og:locale` | The site's locale as `language_TERRITORY`; default `en_US` |
| `og:locale:alternate` | Other supported locales, as an array |
| `og:site_name` | The name of the larger site the page belongs to; rarely needed for an app |

## Implementation

The samples here are HTML; the site association JSON printed on the same pages is on [Universal Links and the site association file](universal-links.md). The Open Graph tags in the `<head>`, without the book's comments, which are in the Rules above [@ux-website p.1007] ([full listing](../raw/chapters/ux-website.md#p1007)):

```html
<meta name="og:title" content="The Title" />
<link rel="icon" href="path/to/icon" type="image/png" />
<meta name="og:image" content="path/to/image.png" />
<meta name="og:video" content="path/to/video.mp4" />
```

The Smart Banner tag, with the app's identifier [@ux-website p.1009]:

```html
<meta name="apple-itunes-app" content="app-id=123456789">
```

## Pitfalls

- The book writes the Open Graph tags with a `name` attribute; it does not discuss the attribute. Left for the currency check. [@ux-website p.1007]
- **Not in the book:** sizes or formats for `og:image` and the icon. [@ux-website p.1007]
- **Not in the book:** where to find the app's identifier for the Smart Banner; the book says only to hunt it down. [@ux-website p.1009]
- **Not in the book:** where a large company's press contact should live on the site, or what it should hold. [@ux-website p.1002]

## Since the book

- **Book gap:** Apple's technote on link previews writes the Open Graph tags with the `property` attribute (`<meta property="og:title" content="iPhone" />`), not `name`. It also asks for the same metadata for every user agent, a short `og:title` without the site name (that goes in `og:site_name`), and metadata on the linked page itself: previews follow server-side redirects but not `meta` redirects. ([Apple: TN3156: Create rich previews for Messages](https://developer.apple.com/documentation/technotes/tn3156-create-rich-previews-for-messages), checked 2026-12-01)
- **Book gap:** Sizes: icons square and at least 108 pixels per side, images at least 900 pixels wide (under 150 pixels they may be ignored or shown as an icon), the page itself at most 1 MB and its icons, images and videos at most 10 MB together. Avoid text in the preview image; if you have no image of sufficient size or quality, use an `apple-touch-icon` instead. ([Apple: TN3156: Create rich previews for Messages](https://developer.apple.com/documentation/technotes/tn3156-create-rich-previews-for-messages), checked 2026-12-01)
- **TN3156, 2024-04:** Apple's technote names no video network. It says to point `og:video` at the video file itself rather than an embeddable video page: a downloadable file such as MPEG-4 plays automatically, an HLS stream needs a tap, and video that needs embedding HTML does not play inline. ([Apple: TN3156: Create rich previews for Messages](https://developer.apple.com/documentation/technotes/tn3156-create-rich-previews-for-messages), checked 2026-12-01)
- **Book gap:** The Smart App Banner's `app-id` is the app's Apple ID in App Store Connect (App Information, General Information), or the number between `id` and `?` in the app's link in App Store Marketing Tools. An optional `app-argument` passes a URL to the installed app, for example to open the page's content there. The banner does not appear in a frame or in the iOS simulator, nor on devices or in regions where the app is unavailable. ([Apple: Promoting Apps with Smart App Banners](https://developer.apple.com/documentation/webkit/promoting-apps-with-smart-app-banners), checked 2026-12-01)
- **By 2026-12:** The marketing guidelines now link Apple's marketing tools at `toolbox.marketingtools.apple.com`. They generate embeddable code that leads to the App Store product page with a badge, the app icon or a QR code. ([Apple: Marketing Resources and Identity Guidelines](https://developer.apple.com/app-store/marketing/guidelines/), checked 2026-12-01)

## Related

- [Universal Links and the site association file](universal-links.md): links and QR codes that open the app, shared web credentials and Associated Domains
- [App voice](app-voice.md): the tone the site should share with the app
- [Voice types](voice-types.md): five example voices and the apps that use them
