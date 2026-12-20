# The steps of a thorough redirect plan

This is the full list of steps for a site move, in four phases. Each step is a statement that is true when the step is done, followed by how to confirm it. In the plan written for the person, every step carries a state (done, open or does not apply), an owner and a date.

Steps marked **Redirects** are done with the connector's tools. The others are done by the person or their team, and the plan records the answer.

## Phase 1. While the new site is being built

### Ownership

1. **The redirect map has a named owner who starts before the build freeze.** Name the person and compare their start date with the freeze. After the freeze the map cannot change a single new URL.
2. **The place the redirects will live is known, with its limits.** Ask whether it takes pattern rules. Shopify redirects are one to one with no patterns, so a large catalog needs a bulk file. Ask which system answers when the platform's limit is passed, such as a CDN, and who deploys to it. `platform-notes.md` has the questions and known limits for each platform.

### The list of old URLs

3. **The list is built from every source, not one.** A full crawl, the XML sitemap, the Search Console pages report, landing pages from analytics, the pages other sites link to, server log requests and the redirects the old site already has. Each source holds pages the others miss. **Redirects:** `build_url_list` combines them and counts each group.
4. **Every old URL has its current status code recorded.** Crawl the list and keep the response code for each URL. A URL that is already broken and still has links or traffic stays on the list.
5. **The redirects the old site already has are on the list.** Each of their old addresses has to point straight at its new page. Left out, they stop working on launch day or run through a second redirect.
6. **URL variations have one answer.** With and without www, http and https, trailing slashes, upper and lower case, and tracking parameters.
7. **Files that earn traffic are covered.** PDFs, images and feeds that people or other sites request. `build_url_list` leaves these out, so they need a list of their own.
8. **The pages that matter most are marked.** Pages with links from other sites, pages with revenue or leads over the last 12 months, top landing pages, and pages that AI assistants cite. These get checked by hand in phase 2.
9. **Pages no other page links to are found while the old site is still up.** A crawl cannot reach them, so they come from analytics and Search Console.
10. **When several sites merge into one, each is listed separately.** Two of them will have a page on the same topic, and which one survives is a decision to make on purpose.

### Decisions

11. **Retired content has a rule for each case.** Redirect to the closest replacement, keep the page live, or let it return 410. **Redirects:** a rule set records these (`send_to` and `leave_unmatched`).

### The baseline

12. **The numbers from before the move are saved outside the old platform.** Export the Search Console performance report by page for the full 16 months it keeps, organic landing pages with sessions and revenue from analytics, and the count of indexed pages. After launch these are the only record of what normal looked like.
13. **The monitoring dashboards exist before launch day.** Set up each one in "Dashboards to watch" below while there is still time to fix access. After a domain change, the new domain is added and verified in Search Console and the old one stays verified.

## Phase 2. Before launch

### The map

14. **The list of new URLs comes from the built site, not from a naming rule.** Wait until the catalog and content are imported on staging, then crawl it or export its URLs. New URLs predicted from a pattern often differ from what the platform made, and each difference is a redirect to a missing page.
15. **Both lists are clean before matching starts.** **Redirects:** `build_url_list` for each side, then `match_urls` or `match_files`.
16. **Rules cover the bulk and people decide the valuable pages.** **Redirects:** run the marked pages from step 8 as their own small match and read every row with the person, then review the rows of the full match that need a second look.
17. **Each old URL goes to its closest page, not to a catch-all.** A blanket redirect to the home page or a top category passes almost no value, and Google reads it as a soft 404.
18. **Every old URL with no match has a decision.** A person picks the page, or the URL is left to return 404 or 410 on purpose.

### Testing the map before it is live

19. **No redirect points at a broken page.** Request every destination in the map and confirm a 200.
20. **No redirect passes through another one.** Follow each source and flag any that takes more than one hop. Point the source at the final page.
21. **No redirect loops.** Flag any URL that comes back to itself.
22. **Query strings are tested.** Request a real URL with a tracking parameter and confirm the parameter arrives at the destination. Use the URL shapes that campaigns and affiliates use.
23. **Ad, email and affiliate links are run through the map.** Paid traffic on a redirect chain costs money on every click.
24. **The map is tested by response code, not by reading the file.** Run the full map against staging or the live host and record the status codes. See "Testing a full map" below.

### The new site

25. **The new site's own links go straight to final URLs.** Crawl staging and fix any internal link that answers with a 301.
26. **Canonical tags and the XML sitemap hold only final URLs.** Every sitemap entry returns 200 and is not redirected.
27. **The certificate covers every hostname that redirects.** The bare domain, www and any subdomain. One uncovered hostname turns a redirect into a browser warning.

## Phase 3. Launch day

28. **The redirects go live with the site.**
29. **Caches are cleared before testing.** Purge the CDN and any page cache, then request a redirected URL. A cached copy of the old response outlives the deploy.
30. **A sample from every mapped pattern returns a 301 and the right page.** Include the marked pages from step 8.
31. **Every hostname resolves one way.** http, https, www and the bare domain all end at the same address in one hop.
32. **After a domain change, the Change of Address request is sent in Search Console.** It needs the redirects to be live first. See "When the domain changes" below.

33. **The launch date is marked wherever results are read.** Add an annotation with the date in analytics and in each dashboard, so a later change in traffic can be tied to the move.

## Phase 4. After launch

34. **The full map is run again against the live site.** Server settings often differ between staging and production. **Redirects:** `check_redirects` runs the test from the match. See "Testing a full map" below.
35. **Missed URLs are collected and redirected.** Server logs and the Search Console pages report list the old URLs that return 404. The ones with traffic or links get redirects. **Redirects:** match them against the new site's sitemap.
36. **Search crawlers are reaching new URLs.** In the server logs, verified crawlers fetch the new pages and are not looping through redirects or requesting 404s.
37. **The dashboards are read on every check date.** Go through "Dashboards to watch" below and compare each number with the baseline. A full test of the map shows whether the redirects work. The dashboards show whether search engines and visitors have followed them.
38. **The checks have dates and an owner.** Launch day, one week later and one month later at least, and then monthly until traffic is back to its level before the move. **Redirects:** `check_redirects` with a daily or weekly schedule repeats the test and keeps every result, so the day a redirect changed is on record.
39. **The redirects stay in place for at least a year.** Google's guidance is to keep them as long as possible.

## When the domain changes

A move to a new domain or subdomain adds these steps to the four phases. Search Console's Change of Address tool tells Google that the whole site has moved. It is not used for a move from http to https, between www and the bare domain, or between paths on the same domain.

Before launch:

- **Both domains are verified in Search Console by the same Google account, with owner access.** The tool works on properties at the domain level only, and not on a property that covers one path.
- **Every hostname of the old domain is listed.** The bare domain, www and each subdomain, such as blog or shop. Each one needs its own redirects and its own Change of Address request. A request for the bare domain does not move www.
- **The old domain stays registered, with a valid certificate and a server that answers.** The redirects only work while the old hostnames do.
- **A large site can move one section first.** Google suggests this for medium and large sites, to find faults before the whole site depends on the redirects.

On launch day, in this order:

1. The redirects go live, page to page, including a 301 from the old home page to the new one.
2. The full map is tested (see "Testing a full map").
3. The Change of Address request is sent from the old property, once for each hostname. Google checks the redirect from the home page when the request is made.
4. The new sitemap is submitted on the new property.

After launch:

- **Both properties are read together.** Clicks on the old property should fall as clicks on the new one rise. Add the two and compare the total with the baseline.
- **The redirects stay for at least 180 days after the request, and longer while the old URLs still get visits from search.** After 180 days Google no longer treats the two sites as related. A year or more is the safer plan.
- **A disavow file on the old property is uploaded to the new one.**
- **Bing is told as well.** Bing Webmaster Tools has its own site move tool.
- **Links the team controls are changed to the new domain.** Social profiles, ads, email templates, and the most valuable links from other sites, by asking their owners.

Expect the move to take weeks for a medium site and longer for a large one, and some change in rankings while Google reads the redirects.

## Dashboards to watch

A test of the map is one moment. These reports show the weeks after it. Search Console runs a few days behind, so the first useful reading comes several days after launch.

With a connector for Search Console or analytics in this chat, read these numbers yourself. Otherwise ask the person for an export or a screenshot of each one on the check dates.

| Where | Report | What to watch | What trouble looks like |
|---|---|---|---|
| Search Console | Indexing, Pages | The counts for "Not found (404)", "Redirect error", "Soft 404" and "Page with redirect" | 404s climbing after launch are old URLs the map missed. "Redirect error" means chains or loops. "Soft 404" means redirects to pages Google reads as unrelated. "Page with redirect" rising is expected: those are the old URLs being read. |
| Search Console | Performance, by page | Clicks and impressions on old URLs against new URLs, compared with the same weeks in the baseline | Old URLs lose clicks and the new ones do not gain them. Filter to the marked pages first. |
| Search Console | Settings, Crawl stats | Requests by response: 200, 301 and 404 | A large or growing share of 404 responses, or host errors on launch day. |
| Search Console | Sitemaps | The new sitemap is read with no errors, and discovered pages approach the count of new URLs | Entries reported as redirected or not found. |
| Search Console | Change of Address (domain changes) | The request stays valid on the old property | A warning that redirects from the old domain failed. |
| Analytics | Organic landing pages | Sessions and revenue by landing page against the baseline | A group of pages, such as one category, falling together. |
| Analytics | Views of the 404 page | Which missing URLs real visitors request, and where they came from | Any URL with steady visits. It needs a redirect. |
| Server or CDN logs | Responses by status code and URL | 404s with traffic, the share of 301s, and what search and AI crawlers request | Crawlers looping through redirects or requesting pages that are gone. |
| Bing Webmaster Tools | Site Explorer and crawl reports | The same checks for Bing | 404s or crawl errors that Google's reports do not show. |

Write the readings into the plan on each check date, next to the result of the full test.

## Testing a full map

Steps 24 and 34 test every row of the map, which a person cannot do by hand. The `matches` file from `download_match` is the reference: it says where each old URL should land. There are four ways to run the test. Use the first one that fits.

### A. A check by Redirects, once the site is live

`check_redirects` tests the match against the live site from a server Redirects keeps for checks, and `get_redirect_check` returns the counts and the rows. Section 7 of `SKILL.md` has the steps. It needs nothing installed, it can repeat daily or weekly, and it keeps every result. It tests the first 500 rows on a site until the person shows the site is theirs with a TXT record or Shopify crawler access. It reaches only the public web, so it cannot test a staging site behind a login.

### B. Run the bundled checker

Use this before launch, against a staging host, or when a check by Redirects cannot reach the site. `check_redirects.py` in this skill's folder requests every old URL in a `matches` file and writes one result row per URL. It needs Python 3 and nothing else.

    python check_redirects.py matches.csv --out results.csv

With a shell that can reach the web, run it yourself. Otherwise give the person the file and the command. To test before launch, `--host staging.example.com` sends the requests to another host. It makes 4 requests at a time by default, and `--workers` changes that. Keep the number low on a small server.

A site that blocks automated requests answers with 429 or 403 and the rows come back as `error`. Have the site allow the tool first. On Shopify that is a crawler access signature (see `platform-notes.md`), passed with `--header` once for each of its three values.

### C. A crawler in list mode

The person pastes the old URLs into a crawler's list mode, sets it to follow redirects, and exports the result with the status code and final address of each URL. Compare that export with the `matches` file.

### D. A sample by hand

With a tool of your own that fetches web pages and no shell, test the marked pages from step 8 and a few URLs from each group. Say how many you tested and that it was a sample.

### What each result means

| Result | What happened | What to do |
|---|---|---|
| `ok` | One 301 or 308 to the page in the map | Nothing |
| `wrong_page` | It redirects, and lands somewhere other than the map says | Correct the redirect, or the map when the live page is the better one |
| `not_redirected` | The old URL answers 200 by itself | The redirect was never put in place |
| `missing` | The old URL returns 404 or 410 | Add the redirect |
| `temporary` | It answers with a 302 or 307 | Change it to a 301 |
| `chain` | It reaches the right page through more than one redirect | Point the old URL straight at the final page |
| `broken_destination` | The redirect leads to a page that returns an error | Fix the destination first |
| `loop` | The redirects come back to a URL already visited | Remove the loop |
| `too_many_redirects` | Still redirecting after 10 redirects, so no page was reached | Find the rule that keeps sending the URL on |
| `old_url_error` | The old URL answers with a server error and no redirect | It could not be checked. Fix the error, then test again |
| `blocked` | The site refused the request (401, 403, 429 or a bot challenge) | It could not be checked. Allow the tool through, then test again |
| `error` | No answer, a timeout or a certificate fault | It could not be checked. Test again, then check the host |

The last three results say nothing about whether the redirect works. Count them apart from the broken rows. The bundled checker reports the last four as `error`.

Report the count of each result, and the count by part of the site (products, categories, blog). A fault that hits one whole group usually has one cause, such as a rule that was not loaded. Put the failed rows in a fix list, and write the date, the number tested and the number failed into the plan.
