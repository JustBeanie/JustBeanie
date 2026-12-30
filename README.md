<img src="assets/banner.svg" width="100%" alt="Northern lights over snowy mountains. A glowing cabin stands by a lake with a friendly loch serpent. In front, Beanie, in a green shark hood, stands beside a small orange robot holding a lantern.">

## Hi, I'm Josh Beanie

I build things that run at home and keep working without the cloud. That's mostly Home Assistant, plus radio alerting, hardware, and tools for working with coding agents.

[Links](https://links.fakebeanie.me) · [Open source work](https://justbeanie.github.io/oss-contributions/) · [X](https://x.com/RealBeanie__)

## Things I've built

<p align="center">
<a href="https://justbeanie.github.io/tonewatch/"><img src="assets/card-tonewatch.webp" width="380" alt="ToneWatch: hears two-tone radio pages, records them and sends alerts to your home"></a>
<a href="https://justbeanie.github.io/ha-addons/"><img src="assets/card-apps.webp" width="380" alt="Beanie's Home Assistant Apps: self-hosted apps for docs, ambient light, radio pages and building automation"></a>
<a href="https://justbeanie.github.io/timer-panel-card/"><img src="assets/card-timer.webp" width="380" alt="Timer Panel Card: a Home Assistant timer as one panel, with a live countdown"></a>
<a href="https://justbeanie.github.io/ha-wrapped-integration/"><img src="assets/card-wrapped.webp" width="380" alt="HA Wrapped: a year in review for your home, built from its own history"></a>
<a href="https://justbeanie.github.io/hass-volcano-hybrid/"><img src="assets/card-volcano.webp" width="380" alt="Storz &amp; Bickel Bluetooth LE: runs a Volcano Hybrid from Home Assistant over Bluetooth, with no cloud"></a>
<a href="https://justbeanie.github.io/beanies-skills/"><img src="assets/card-skills.webp" width="380" alt="Beanie's Skills: general ways of working for coding agents, written from scratch"></a>
</p>

Timer Panel Card and HA Wrapped are in the Home Assistant marketplace by default, so you can install them without adding a repository first.

## Fixing things upstream

When I hit a problem in somebody else's project, I try to send back a fix.

<!-- ledger -->
<a href="https://justbeanie.github.io/oss-contributions/"><picture><source media="(max-width: 600px)" srcset="assets/ledger-small.svg"><img src="assets/ledger.svg" width="100%" alt="27 changes merged, 5 outside projects, 358 pull requests in all, 152 marketplace downloads"></picture></a>
<!-- /ledger -->

<!-- highlights -->
- **[Put floor plans behind a login](https://github.com/Hogster/BPS/pull/58)** in Hogster/BPS. Home Assistant served floor-plan images to anyone with the address. They now need a sign-in, and existing images move over by themselves.
- **[Let operators choose how articles are fetched](https://github.com/wasi-master/13ft/pull/55)** in wasi-master/13ft. Adds an optional outside fetcher, so self-hosters can apply their own network rules. Its pages open in a sandbox that blocks scripts.
- **[Handle an empty selection](https://github.com/kschlichter/Home-Assistant-Inovelli-Effects-and-Colors/pull/96)** in kschlichter/Home-Assistant-Inovelli-Effects-and-Colors. Fixes a template error that filled the Home Assistant log when a script call matched no light switches.
<!-- /highlights -->

[See every merged change](https://justbeanie.github.io/oss-contributions/)
