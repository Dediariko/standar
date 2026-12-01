# Set up Internal Link Juicer on WordPress

## Preserve the existing keyword settings

- Check whether the plugin is already installed before you install it, and open its keyword list to see what already exists.

- Record every existing keyword and its target post before you change anything, because an earlier index can hold keywords from months ago.

- Ask the user before you delete any existing keyword, and keep keywords that point to pillar or evergreen articles unless the user orders the deletion.

- Respect the site keyword ownership rules when you add or restore a keyword, and do not create a keyword that would send a service anchor to the wrong page.

## Configure the global limits

- Set a maximum of 3 automatic links per post and a maximum of 1 link per keyword per article.

- Exclude headings from automatic linking and open automatic links in the same tab.

- Turn off automatic keywords from post titles and add keywords only for approved target posts.

- Give each keyword exactly one target post and use varied natural phrasing for different keywords that point to the same target.

- Add a trigger phrase only where it already occurs naturally in a relevant sentence, and leave the page without an automatic link when the phrase does not fit naturally.

## Keep automatic links out of code, motion and interactive blocks

- Exclude code and preformatted blocks from automatic linking in the plugin settings before you rebuild the index, and do not rely on a per article blacklist alone because a blacklist entry did not stop one keyword in this window.

- List every keyword that could match a word inside a code sample, a motion label, a tab label, an embed code block or a button before you rebuild, and remove or rename any keyword that would link inside those places.

- After the rebuild, check the live HTML for each affected page and confirm that no automatic link sits inside a pre element, a code element, a motion label, a tab label or an embed textarea.

- Click every motion tab on the live page after the rebuild and confirm each tab still switches, because a link inside a tab label can break the tab even when the page looks complete.

- When a keyword matches inside code or motion, change the keyword or rewrite the matching phrase in the article body, and never edit the code sample itself to fit the link.

- When the plugin offers no exclusion for code or motion, ask the user whether to remove that keyword or to accept manual links only for that target, and record the choice before you rebuild.

## Rebuild the index and verify live

- Rebuild the keyword index after you save the settings and wait until the rebuild reports complete.

- Record the rebuilt index link count in your report so a later check can compare against it.

- Check the Action Scheduler queue when a rebuild stalls, delete only the stuck index rebuild action, and run the rebuild again by hand.

- Treat a dashboard keyword count that differs by one from your own count as a cumulative display number, and verify by live links instead of chasing the count.

- Purge the site cache after the rebuild and check the live page with a cache busting URL for each keyword anchor.

- Confirm each anchor points to its intended target and that no automatic link appears inside a heading.

- Report the keywords you kept, the keywords you added, the keywords you deleted with approval, and the live checks you ran.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Check whether the site already has an internal linking feature such as Rank Math AI Link Genius before you install a new plugin.

- Prefer manual contextual links for a single important anchor, and use automatic links only for the repeated pillar and evergreen targets.
