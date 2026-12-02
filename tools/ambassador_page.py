#!/usr/bin/env python3
"""Create the share page for an ambassador link: python3 tools/ambassador_page.py <slug> [display name]
Writes i/<slug>/index.html (nice preview on X/Telegram) that forwards to /?a=<slug>#join.
Links also work without this page (404.html forwards /i/<slug>), this just gives a proper preview card."""
import html, os, re, sys
slug = sys.argv[1].lower()
assert re.fullmatch(r'[a-z0-9-]{3,24}', slug), 'slug: 3-24 of a-z 0-9 -'
name = html.escape(sys.argv[2] if len(sys.argv) > 2 else slug)
os.makedirs(f'i/{slug}', exist_ok=True)
open(f'i/{slug}/index.html', 'w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} invited you to Wen Date</title>
<meta name="description" content="Skip the waitlist: join Wen Date as a Founding member. Dating, friends and networking for crypto people, verified members only.">
<meta name="robots" content="noindex">
<meta property="og:type" content="website">
<meta property="og:url" content="https://wendate.app/i/{slug}">
<meta property="og:title" content="{name} invited you to Wen Date">
<meta property="og:description" content="Skip the waitlist and join as a Founding member. Verified members only, invite-only.">
<meta property="og:image" content="https://wendate.app/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@Wendateapp">
<meta name="twitter:title" content="{name} invited you to Wen Date">
<meta name="twitter:description" content="Skip the waitlist and join as a Founding member.">
<meta name="twitter:image" content="https://wendate.app/og.jpg">
<link rel="canonical" href="https://wendate.app/">
<meta http-equiv="refresh" content="0; url=/?a={slug}#join">
<script>location.replace('/?a={slug}#join');</script>
</head><body style="background:#000;color:#fff;font:16px system-ui,sans-serif;display:grid;place-items:center;min-height:100vh;margin:0">
<p><a href="/?a={slug}#join" style="color:#fff">Continue to Wen Date</a></p>
</body></html>
''')
print(f'https://wendate.app/i/{slug}')
