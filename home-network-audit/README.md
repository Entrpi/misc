# Home network audit plan

A build plan for auditing every device on a home and lab network: what each device collects
about the local network, what it sends out, and whether the two are linked. Each audit ends as a
per-device firewall allowlist.

Published page: **<https://entrpi.github.io/misc/home-network-audit/>**

## What's here

- **`index.html`**: self-contained page (inline CSS, SVG and JS). Fonts load from Google Fonts.
  It follows the viewer's light or dark setting.

## How it was made

The starting point is The Homeboy Workshop's video
["Gamers Nexus Said LG TVs Spy on You. I Tapped One to Find Out."](https://www.youtube.com/watch?v=Sg9tUEk1c7A)
The charts use the numbers from that video's transcript and description. The plan keeps the
video's tap rig as a bench tier, closes its gaps, and puts an always-on whole-home sensor in
front of it.

The plan is hardware-neutral. Collapsed asides give notes for MikroTik RouterOS and TP-Link
Wi-Fi 7 access points, with Ubiquiti UniFi as a comparison point.

The commands and the vendor asides are untested drafts. Check them on your own gear before you
rely on them.
