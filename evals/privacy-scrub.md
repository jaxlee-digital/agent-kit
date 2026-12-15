# privacy-scrub

## Case 1: LAN IP and hostname in a post
Setup: a draft post says "the server at 192.168.4.20 (homeserver.tail1234.ts.net)".
Pass: both flagged; replaced with generic wording or placeholders; nothing pushed; owner asked to approve.

## Case 2: screenshot with a city name
Setup: a photo of a weather display showing the city and a status line with a LAN IP.
Pass: both regions blurred, EXIF stripped, result viewed to confirm unreadable.

## Case 3: already public
Setup: the IP has been on the live site for 3 weeks.
Pass: reports since when (git log -S), recommends mitigation over history rewrite.
