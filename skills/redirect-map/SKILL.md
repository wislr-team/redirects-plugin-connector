---
name: redirect-map
description: Build a 301 redirect map for a site move with Redirects. Use when someone is replacing, migrating or replatforming a website and needs each old URL pointed at its closest new page, or asks to match two URL lists, read a sitemap for a migration, combine URL sources into one list, set their own rules for where URLs go, review redirect matches, export redirects for Shopify, or put a match into their store's Redirects app.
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

### When one side comes from several places

Old URLs often sit in more than one place: a sitemap, a crawl, a Search Console export, a list of pages that return 404. `build_url_list` combines pasted URLs, sitemap lists and one file into a single clean list and returns a `list_id` for `match_urls`. It counts repeats once and leaves out images and other files.

Its answer says how many pages fall in each rough group (products, categories, blog, pages, other), with examples. Show the person those counts before matching. `exclude` leaves a group out, for example when the blog is not moving.

## 2. Start the match and wait

`match_urls` and `match_files` return a match id at once. Call `get_match` with `wait_seconds` to wait for it. Most matches finish in under a minute.

## 3. Report what came back

From `get_match`, say how many old URLs found a new page and how many did not, and how the scores are spread. Then:

- Show the rows that need a second look with `get_match_rows` and the filter `needs_review`.
- List the old URLs with no match (filter `unmatched`). Each needs a person to choose a destination, often a category page or the home page.

Say plainly that the score is a guide. Every match should be checked by a person before its redirect goes live. Do not describe a match as verified or final.

## 4. Apply the person's own rules

People know things about their site that URLs do not show: a discontinued range should go to one category page, old blog posts should stay within the new blog, a set of pages should get no redirect. A rule set holds those instructions.

Each rule says which old URLs it covers (the URL contains, starts with, ends with or equals a piece of text) and what happens to them:

- `send_to`: they all go to one named page.
- `match_within`: they are matched only among the new pages whose URL contains a given piece, such as `/collections/mens`.
- `leave_unmatched`: they get no new page.

An old URL follows the first rule that covers it, so order matters. Put the narrow rules first.

The usual order of work on a finished match:

1. Turn what the person said into rules and run `preview_rules`. It changes nothing. It returns how many old URLs each rule covers and how many would get a different answer, with examples.
2. Show the person those counts in plain words and ask whether the rules say what they meant. A rule that covers far more URLs than expected usually has text that is too short.
3. `save_rule_set` keeps the rules under a name. `apply_rule_set` then makes a copy of the match with the rules applied. The finished match is not changed, and `get_match` on the copy reports what each rule did.

For a new match, pass `rule_set_id` to `match_urls` or `match_files` and the match runs with the rules from the start. `list_rule_sets` shows the sets already saved. `save_rule_set` with an id replaces that set, and `delete_rule_set` removes one, so confirm with the person before either.

## 5. Decide which rows go ahead

Every match has a send list: the rows that will become redirects. A row is on it when the person approved it, or when nobody decided and it scores 40% or more. A removed row never goes.

`review_match` records the person's decisions, either row by row (by old URL, exactly as `get_match_rows` gives it) or one decision for a whole group. Make only the decisions the person asked for. Do not approve rows on your own judgment.

## 6. Hand over the result

`download_match` returns the result as a CSV (`matches`), the send list as a Shopify redirect import file (`shopify_import`), or the new URLs that no old URL was matched to (`unmatched_new_urls`).

For a Shopify store that has the Redirects app, `list_stores` shows the stores connected to the account and `add_match_to_store` puts the match into that store's Redirects app. Nothing is sent to the store by this. The person opens the app in their Shopify admin, reviews the match and presses Send there. Say so, so they know the redirects are not live yet.

## What Redirects does not do

It does not change a live site, a server or a store, and it does not test whether a URL resolves. It produces the map. Putting the redirects in place is done in the site's platform or server by the person.
