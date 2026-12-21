---
name: redirect-map
description: Plan and build the 301 redirects for a site move with Redirects. Use when someone is replacing, migrating, redesigning or replatforming a website, or changing its domain, and asks for a redirect plan, a redirect strategy, a migration checklist or a redirect map. Also use when they need each old URL pointed at its closest new page, or ask to match two URL lists, read a sitemap for a migration, combine URL sources into one list, set their own rules for where URLs go, review redirect matches, export redirects for Shopify, put a match into their store's Redirects app, test a match's redirects against the live site, watch them on a schedule, find out when a redirect broke, or work out what to check after a launch.
---

# Planning and building redirects with Redirects

Redirects matches the URLs of a site being replaced (the old URLs) to the URLs of the site replacing it (the new URLs). Each old URL gets its closest new URL and a score from 0 to 1. The work is done by the Redirects connector's tools.

A request for a redirect map goes straight to sections 1 through 6. A request to test or watch the redirects of a site that is live goes to section 7. A request for a redirect plan, a redirect strategy or help with a migration starts with the plan below, which uses those sections along the way.

## The redirect plan

A redirect plan covers the whole job around the map: which old URLs exist, which of them matter most, where each one goes, who puts the redirects in place, and what gets tested after launch.

**Read the `redirect-plan` file in this skill's folder before writing a plan.** It lists every step in four phases (while the site is being built, before launch, launch day, after launch), with how to confirm each one and which steps the connector's tools do. It also names the Search Console, analytics and log reports to watch after launch, and the extra steps for a change of domain, including Search Console's Change of Address tool. Work from that list. Do not write a plan from memory.

Open with these four questions, leaving out any the conversation has already answered:

1. What is changing: the platform, the domain, the URL structure, or more than one?
2. What date does the new site go live, or has it launched already?
3. Which platform is the old site on, which is the new one on, and where will the redirects be put in place (the platform, the web server, a CDN)? Who does that?
4. Is any part of the old site being retired and not rebuilt?

When the person names a platform for the old site or the new one (Shopify, Adobe Commerce or Magento, Salesforce B2C Commerce, WordPress, BigCommerce, Webflow), read its section in the `platform-notes` file in this skill's folder. It holds the questions to ask for that platform and what is known about its redirects, such as limits and paths that cannot be redirected. For any other platform, use the general questions at the top of that file.

Then go through the phases with the person in order, starting at the phase their dates put them in. A site that has already launched starts at phase 4. Do the steps marked **Redirects** with the tools as you reach them (sections 1 through 7 below), and fill the plan with the counts the tools return for their site. Do not hand over a generic checklist.

Two parts of the plan need extra care:

- **The pages that matter most.** Redirects does not know which pages bring in traffic, sales or links. Ask the person for their top pages, a few hundred at most, and run them as a second, small match: the top pages as `old_urls` in `match_urls`, against the same new list. Every row of a small match can be read with `get_match_rows`, so go through all of them with the person.
- **Testing after launch.** Once the new site is live, the `check_redirects` tool tests the match against it and a schedule repeats the test (section 7). Before launch, or where the tool cannot reach, the `redirect-plan` file gives the other ways to test and what each result means. Put the tests in the plan with calendar dates worked out from the launch date: launch day, one week later and one month later.

Finish by writing the plan as one document the person can keep: what is changing and when, every step with its state (done, open or does not apply), its owner and its date, the counts from the tools, the decisions still open (each old URL with no match is one), and the dated tests. Offer to pick the plan up again at each test.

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
- List the old URLs with no match (filter `unmatched`). Each needs a person to choose a destination, often the closest category page.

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

The connector's export tool returns the result as a CSV (`matches`), the send list as a Shopify redirect import file (`shopify_import`), or the new URLs that no old URL was matched to (`unmatched_new_urls`).

For a Shopify store that has the Redirects app, `list_stores` shows the stores connected to the account and `add_match_to_store` puts the match into that store's Redirects app. Nothing is sent to the store by this. The person opens the app in their Shopify admin, reviews the match and presses Send there. Say so, so they know the redirects are not live yet.

## 7. Check the redirects once the new site is live

`check_redirects` tests a finished match against the live site. Each old URL is requested from a server Redirects keeps for checks and followed to where it ends. The tool returns a check id at once. `get_redirect_check` with `wait_seconds` waits for the check and returns its counts in four groups:

- **Working.** One permanent redirect to the page in the match.
- **Working, needs a fix.** The right page, reached through a chain of redirects or by a temporary one (302, 303 or 307).
- **Broken.** No redirect, a 404, the wrong page, a destination that returns an error, a loop, or a chain that never reaches a page.
- **Could not check.** The site refused the request, or it failed. This says nothing about whether the redirect works, so do not report these rows as broken.

Report the four counts, then read the broken rows, which `get_redirect_check` returns by default, and go through them with the person. Each row has the old URL, the page it should lead to, the result, the day that result began, the number of redirects, and where the old URL ends. The table at the end of the `redirect-plan` file says what to do about each result.

What a check covers:

- It tests the first 500 matched rows on a site. It tests every row once the person has shown the site is theirs, with a TXT record on the domain or, for a Shopify store, with crawler access. Both are added on the match's Monitor page in the Redirects web app. Crawler access can also be added in the Redirects app in the Shopify admin.
- Crawler access is a secret. Never ask for it and never accept it in the conversation.
- A site nobody has shown to be theirs takes a set number of checks a day, from every account together. A check refused for that reason says so, and showing the site is theirs lifts the limit.
- Many rows that could not be checked on a Shopify store usually mean Shopify slowed the requests. Crawler access lets them through.

To keep watching, call `check_redirects` with `repeat` set to `daily` or `weekly`. The match is then checked on that schedule, and the person who set it is told in Redirects when rows stop working. `off` ends the schedule. Ask the person before starting or ending one.

Every check is kept. `list_redirect_checks` gives the history of a match's checks, or the account's checked matches when no match is named. `get_redirect_check` with the filter `changed` returns the rows whose result differs from the check before, each with the day its result began. Use these when someone asks when a redirect broke or what changed since last week.

## What Redirects does not do

It does not change a live site, a server or a store. It produces the map and tests the redirects once they are live. Putting the redirects in place is done in the site's platform or server by the person. A check reaches only sites on the public web. A staging site behind a login is tested by the person with their own crawler, and the `redirect-plan` file says how. Do not run a test from the person's computer.
