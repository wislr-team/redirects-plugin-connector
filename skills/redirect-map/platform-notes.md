# Platform notes for a redirect plan

Read the section for the platform the site is moving to, and the one it is moving from. Each section has the questions to ask the person and what is known about how that platform handles redirects.

Platforms change their limits. A number here that the plan depends on should be confirmed in the platform's own help pages before launch, and the plan should say that it was.

## Any platform

Ask these when the platform is not listed below, and use them as a check on the ones that are:

1. Where are redirects entered, and who has access to that screen or file?
2. Is there a limit on how many redirects the platform holds, or on the length of a URL?
3. Can it take a pattern that covers many URLs, or does every old URL need its own entry?
4. How is a large file loaded: an import screen, an API, or a server file?
5. Does a new redirect work at once, or only after a publish, a deploy or a cache purge?
6. How are query strings, upper and lower case and trailing slashes treated?
7. Does the platform create redirects by itself when a page's address is changed?
8. Does the site block automated requests, and how is a crawler allowed through for the crawl and the tests?
9. Can the new site be reached before launch, for the list of new URLs?

## Shopify

Questions to ask:

1. Is the store on Shopify Plus? The plan decides how many redirects the store can hold.
2. Is the new store live, or still behind a password? A store behind a password cannot be read by sitemap, so the new URLs come from an export.
3. Are the product, collection and page handles final? The new URLs are built from them.
4. Does the store have the Redirects by WISLR app? With it, `add_match_to_store` puts the match in the store for review.
5. Will the old domain be connected to the store, or is the domain staying the same?
6. Has crawler access been set up for the people and tools that will crawl and test the store?

What is known:

- **The URL structure is fixed.** Products are at `/products/`, collections at `/collections/`, pages at `/pages/` and blog posts at `/blogs/<blog>/`. Only the handle at the end can be chosen.
- **Every old URL needs its own entry.** Shopify has no pattern or wildcard redirects on the server. A large catalog needs a bulk file, which is what `download_match` with `shopify_import` returns.
- **Limits.** A store holds 100,000 redirects, and 20,000,000 on Shopify Plus. One entry can be 1,024 characters long. When the map is larger than the limit, the redirects for the most valuable pages go in first.
- **The entry format.** "Redirect from" is a path that starts with `/`, with no domain. "Redirect to" can be a path or a full address. Load a large file in batches of about 1,000 rows, so a fault is easy to find.
- **A redirect only works when the old path would otherwise return 404.** A path that still shows a live page in the store is not redirected.
- **Four paths cannot be redirected when used alone:** `/cart`, `/products`, `/collections` and `/collections/all`. Longer paths under them work, such as `/products/old-name`.
- **Query strings are matched exactly.** Each combination of parameters needs its own entry, and Shopify stores the parameters in alphabetical order. For campaign URLs, redirect the address without its parameters.
- **Chains are refused.** Shopify does not accept a redirect whose destination is the "Redirect from" of another entry.
- **Shopify slows down automated requests that are not signed.** A crawl of the store, or a test of the map after launch, can be answered with 429 errors.

Recommend crawler access before any crawl or test:

1. In the Shopify admin, open Online Store, then Preferences, and find Crawler access.
2. Create a signature. It gets a name, one domain and a period after which it expires.
3. Put the three values it gives (`Signature-Input`, `Signature` and `Signature-Agent`) into the crawler as request headers. With `check_redirects.py`, pass each one with `--header`. For a check run by Redirects, the store's owner adds the three values on the match's Monitor page at app.redirects.net or in the Redirects app in the Shopify admin.
4. A signature covers one domain. A store with several domains needs one for each, and an expired one has to be made again.

The signature is a secret. Ask the person to enter it in their own tool. Do not ask them to paste it into the chat.

## Adobe Commerce and Magento

Questions to ask:

1. Is the site moving to Adobe Commerce or away from it, and which version?
2. Do product and category URLs end in a suffix such as `.html`, and do product URLs include the category path?
3. How many websites and store views are there, and which domain or path does each one use? A redirect belongs to one store view.
4. Who loads the redirects, and how? The admin adds custom rewrites one at a time. A large map is loaded with an extension, or with rules at the web server or the CDN.
5. Does the old site have layered navigation URLs with filter parameters in the search index?

What is known:

- **Redirects are URL rewrites.** They are under Marketing, then SEO & Search, then URL Rewrites. A custom rewrite has a request path, a target path, a store view and a type, 301 or 302.
- **The platform makes its own 301s.** With "Create Permanent Redirect for URLs if URL Key Changed" set to Yes, changing the URL key of a product, category or page adds a redirect from the old key. These cover changes made inside the catalog, not URLs from another platform.
- **Turning off automatic rewrite generation removes the existing rewrites of that type.** Confirm the setting before anyone changes it during the build.
- **Filter and sort URLs are usually left out of the map.** They are variations of a category page.
- **Redirects has its own extension for this platform.** Redirects By WISLR is in the Adobe Commerce Marketplace (https://commercemarketplace.adobe.com/redirects-by-wislr-module-redirects.html). It works on Magento Open Source and Adobe Commerce 2.4.4 and later. It runs a match against a store view's pages inside the admin, imports the approved matches as URL rewrites in bulk, and can undo an import. It also imports a match file made in this chat, so offer it when the person asks how to load a large map.

## Salesforce B2C Commerce

Questions to ask:

1. Is the storefront built on SFRA or SiteGenesis, or is it headless?
2. How many sites and locales are there, and which hostnames does each answer on?
3. Do the old URLs include the platform's long form, such as `/on/demandware.store/Sites-...`?
4. Who has Business Manager access, and how do changes reach production?
5. How many redirects does the map need? The platform's quotas are small, so a large map may have to live at the CDN.

What is known:

- **Redirects are mappings in Business Manager.** Static mappings cover one URL each. Dynamic mappings take a wildcard, which has to be at the start or the end of the URL and not both.
- **Static mappings do not cover everything.** They cannot map one B2C Commerce URL to another, and they cannot redirect static files such as images.
- **Salesforce recommends pointing a mapping at an ID.** The destination is given as a product or category ID, and the platform builds the address, so the redirect survives a later change of URL.
- **Old category and folder URLs are kept by the URL archive** on staging and production, and the platform can redirect them.
- **Quotas.** Salesforce's training material gives 50,000 URL redirects for a site, and about 18,000 static and 18,000 dynamic mappings. Confirm the current figures before the map is built around them.

## WordPress and WooCommerce

Questions to ask:

1. What is the permalink structure of the old site and of the new one? Dates in post URLs, a `/category/` base, and the `/product/` and `/product-category/` bases in WooCommerce all change the map.
2. Where will the redirects live: a plugin, the web server's configuration, or the host's control panel?
3. Is there a CDN or a page cache in front of the site? It has to be purged after the redirects are loaded.
4. Is it one site, a multisite network, or a site with language folders?
5. Are tag, author and date archives, attachment pages and feeds moving, or being retired?

What is known:

- **WordPress has no redirect screen of its own.** Redirects come from a plugin, the server or the host.
- **A large map is better placed at the web server or the CDN.** A plugin runs after WordPress has started, on every request it handles.
- **Redirect plugins import a CSV.** The Redirection plugin reads a source and a target in each row, with optional columns for a pattern and the status code. Import a few rows on staging first and confirm they were not read as patterns.
- **WordPress redirects some URLs by itself.** It follows a post whose slug was changed, and it guesses a close page for some addresses that are missing. In a test, an old URL that lands on a guessed page counts as `wrong_page` unless that page is the one in the map.

## BigCommerce

Questions to ask:

1. Is the store on a plan that includes the redirect import?
2. Does the store have more than one storefront or domain?
3. Are any patterns needed? The control panel has no wildcard redirects.

What is known:

- **Redirects are under Settings, then 301 Redirects,** with an import for a CSV. The import screen has a sample file that shows the columns.
- **A redirect can point at a product, category, brand or page** and not at a fixed address. It then follows that item when its URL changes.
- **BigCommerce's pages do not give a limit on the number of redirects.** Ask the person to confirm it for a large map.

## Webflow

Questions to ask:

1. Is the site on a paid site plan? Redirects need one.
2. Does the site already have redirects? An import replaces all of them.

What is known:

- **Redirects are in the site's settings, under Publishing.** They take effect when the site is published.
- **A CSV import removes the redirects already there.** Export the current ones, add the new rows to that file, and import the combined file.
- **Patterns are supported.** `(.*)` captures part of the old path and `%1` places it in the new one. A plain `*` is read as a literal character, and characters such as `?`, `=`, `&` and `-` are escaped with `%`.
- **The import file has two columns,** the old path starting with `/` and the destination, and can be up to 16 MB.
