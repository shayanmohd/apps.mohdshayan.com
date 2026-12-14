# Noor Hidayah: forwarding pages

Noor Hidayah's public pages moved back to the app's own site, https://noorhidayah.com,
on 15 December 2026 (see the app repository's ADR
`docs/adr/public-pages-back-on-noorhidayah-2026-12-14.md`). The files here only send old
links there. The other apps on this site are unchanged.

| Old address | New address |
|---|---|
| https://apps.mohdshayan.com/noor-hidayah/ | https://noorhidayah.com/en |
| https://apps.mohdshayan.com/noor-hidayah/for-pilgrims.html | https://noorhidayah.com/en/pilgrims |
| https://apps.mohdshayan.com/noor-hidayah/for-operators.html | https://noorhidayah.com/en/for-operators |
| https://apps.mohdshayan.com/noor-hidayah/about.html | https://noorhidayah.com/en/about |
| https://apps.mohdshayan.com/noor-hidayah/contact.html | https://noorhidayah.com/en/contact |
| https://apps.mohdshayan.com/noor-hidayah/faq.html | https://noorhidayah.com/en/faq |
| https://apps.mohdshayan.com/noor-hidayah/terms.html | https://noorhidayah.com/en/terms |
| https://apps.mohdshayan.com/noor-hidayah/privacy-policy.html | https://noorhidayah.com/en/privacy |
| https://apps.mohdshayan.com/privacy-policies/noor-hidayah-privacy-policy.html | https://noorhidayah.com/en/privacy |
| https://apps.mohdshayan.com/privacy-policies/noor-hidayah-support.html | https://noorhidayah.com/en/support |
| https://apps.mohdshayan.com/privacy-policies/noor-hidayah-delete-account.html | https://noorhidayah.com/en/delete-account |

Each page names the new address as canonical, is `noindex`, shows the link, and forwards
with a script (with a meta refresh when scripts are off). The script adds `?from=apps` and
does nothing when the page's own address already carries `from`: such a visit was sent back
by a redirect cached from the old noorhidayah.com, so stopping there means the two sites
can never loop.

While these pages are up, do not roll noorhidayah.com back to a deployment from before
15 December 2026; revert this change first, or roll forward.

The generator, its sources, the assets and the scoped sitemap were removed with the pages.
