# Redirects plugin for Claude

Build the 301 redirect map for a site move from a conversation with Claude.

Redirects by WISLR matches the URLs of a site being replaced to the URLs of the site replacing it. Each old URL gets its closest new page and a score from 0 to 1, so that every old page can redirect somewhere sensible when the new site goes live.

## What is in this plugin

| Part | What it does |
| --- | --- |
| `skills/redirect-map` | Teaches Claude the job: get the two URL lists, start a match, wait for it, report the weak and unmatched URLs, and hand over the result file. |
| `.mcp.json` | Points Claude at the Redirects connector at `https://app.redirects.net/mcp`. |

There are no hooks, commands, agents or scripts. The plugin runs nothing on your computer.

## What you can ask

- "Read the sitemaps of our old site and our new site and match them."
- "Match these two CSV files and show me the matches that need a second look."
- "Which old URLs have no match in my latest Redirects match?"
- "Give me the Shopify import file for that match."

## What you need

A Redirects account. It is free, and you can create one while connecting. The first time Claude uses the connector you sign in to Redirects and choose whether to allow it.

## What is sent where

The plugin sends data to one place: the Redirects connector at `app.redirects.net`.

- When you ask for a match, Claude sends the URL lists or files you gave it, or the sitemap addresses to read, and a name for the match.
- Redirects fetches a sitemap only from the public web, and only when you ask for one to be read.
- Redirects returns the status of your matches, their rows and their result files.

Redirects does not receive the rest of your conversation. Matches and results are kept in your own Redirects account. You can end Claude's access at any time in your Redirects profile, under Connected assistants.

Privacy policy: https://www.redirects.net/privacy-policy

## A note on the scores

A score is a guide. Every match should be checked by a person before its redirect goes live, and an old URL with no match needs a person to decide where it goes. Redirects builds the map. It does not change a website, a server or a store.

## Support

support@redirects.net, or https://www.redirects.net/claude-connector

## License

MIT. See `LICENSE`. The license covers the files in this repository. The Redirects service is covered by its own terms.

Terms of service: https://www.redirects.net/terms-of-service
