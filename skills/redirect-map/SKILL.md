---
name: redirect-map
description: Build a 301 redirect map for a site move with Redirects. Use when someone is replacing, migrating or replatforming a website and needs each old URL pointed at its closest new page, or asks to match two URL lists, read a sitemap for a migration, review redirect matches, or export redirects for Shopify.
---

# Building a redirect map with Redirects

Redirects matches the URLs of a site being replaced (the old URLs) to the URLs of the site replacing it (the new URLs). Each old URL gets its closest new URL and a score from 0 to 1. The work is done by the Redirects connector's tools.

## 1. Get the two lists

Ask which site is being replaced and which is replacing it, then take each list the easiest way the person has it:

- **Files.** Two CSV or text files with the URLs in one column, or one URL per line. Use `match_files`. A file can hold up to 250,000 URLs and 150 MB.
- **Sitemaps.** `read_sitemap` takes a sitemap address or a home page and returns a `list_id`. `path_contains` narrows it to one part of a site, such as `/products/`. Pass the ids to `match_urls` as `old_list_id` and `new_list_id`.
- **Text.** Short lists pasted into the chat go to `match_urls` as `old_urls` and `new_urls`, up to 2,000 URLs each.

The two sides can come from different sources, such as a crawl export of the old site and the sitemap of the new one. A staging site that is not on the public web cannot be read by sitemap, so ask for a file.

If `match_files` answers that this app cannot send files to the connector, use the sitemap or text route, or point the person to the upload page the answer names.

## 2. Start the match and wait

`match_urls` and `match_files` return a match id at once. Call `get_match` with `wait_seconds` to wait for it. Most matches finish in under a minute.

## 3. Report what came back

From `get_match`, say how many old URLs found a new page and how many did not, and how the scores are spread. Then:

- Show the rows that need a second look with `get_match_rows` and the filter `needs_review`.
- List the old URLs with no match (filter `unmatched`). Each needs a person to choose a destination, often a category page or the home page.

Say plainly that the score is a guide. Every match should be checked by a person before its redirect goes live. Do not describe a match as verified or final.

## 4. Hand over the file

`download_match` returns the result as a CSV (`matches`), a Shopify redirect import file holding only the stronger matches (`shopify_import`), or the new URLs that no old URL was matched to (`unmatched_new_urls`).

## What Redirects does not do

It does not change a live site, a server or a store, and it does not test whether a URL resolves. It produces the map. Putting the redirects in place is done in the site's platform or server by the person.
