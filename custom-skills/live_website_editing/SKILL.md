# Live Website Editing

## Approve the scope and the facts

- Get the user's explicit approval for the scope before you change a live site.

- Use only facts the user supplied or values already stored in the editor for names, numbers, links, ratings and claims.

- Report a missing or zero value for later correction instead of filling it in with a guess.

- Sign in only through the browser secure login flow and never ask for a password in chat.

## Edit one thing at a time

- Finish and save one edit to a post or page before you start a second edit to the same post or page.

- Batch related additions to the same post into one save when they belong together.

- When a standard menu save does not persist after a reload, publish the same menu change through the theme customizer as a fallback and then check the live menu.

- Keep the wording, links, images and layout outside the approved scope unchanged and say what you left unchanged.

- Do not delete template or demo content as cleanup unless the user explicitly ordered that deletion. Treat retained demo content as preserved and not as a defect to remove.

- Edit a block page only in its visual editor and never through its code editor. A code editor save can empty a field while still reporting success.

- Reload the editor after each save and confirm each edited text is still present before you call the save successful. Do not trust a Page updated notice alone.

- Stop editing and save nothing when the editor canvas shows only the page title and its sections are invisible. Report the blank canvas and ask the user how to proceed instead of changing a plugin version on the live site.

## Check neighbours and display states

- After a container or background change, check the sections directly above and below it in desktop and mobile previews and on the live page.

- Restore a broken neighbouring section from an earlier editor revision when that revision shows the original value.

- Check a header logo in both the unscrolled state and the scrolled state before you call a mobile appearance a device specific fault.

- Check a change on desktop and on a mobile preview before you describe it as done.

## Verify live and report honestly

- Verify each change on the live page, not only in the editor preview.

- When a live check still shows the old version, reload with a cache-busting URL and ask the user to force refresh on their device before you diagnose a new fault.

- Read the single stored value that decides a diagnosis directly before you call the cause definitive, and do not present a demo or a related setting as proof of that value.

- Describe a cause as presumed when only the isolation result is proven and the underlying interaction is not proven.

- Stop a diagnosis at a read step when the user ordered a read step, remove any temporary tool you installed for the read, and restore the plugin list to its prior state.

- Isolate a suspected plugin fault in a session-only troubleshooting mode that leaves visitors unaffected, and add plugins back one at a time while reloading the affected page.

- Repeat the step that makes the fault appear before you name the culprit, and verify the live site is unchanged after you end the troubleshooting session.

- Run a speed check more than once and report the range across runs instead of a single run.

- Do not claim an overall speed improvement when repeat runs move in opposite directions.

- Report what changed, what you left unchanged, and what still needs input from the user.

- Compare a sibling section that renders normally before you diagnose a block fault as a legacy or global conflict. If the sibling uses the same block type and renders, treat the legacy or global conflict premise as unproven.

- Do not downgrade or roll back a block plugin on the live site to diagnose an editor fault without the explicit approval of the user and an immediate revert plan. If the live site breaks after the change, revert to the prior version at once and confirm the live site is restored before further diagnosis.

- Check the state of any unpublished customizer autosave before you publish anything from the theme customizer. Discard an autosave that removes a footer widget before you publish, because publishing would carry that deletion live.

- After a template import reports complete, check the front page and each imported page individually. A slug or title conflict can silently skip a demo page even when the import reports success.

## Stop when the render disagrees

- Treat the render on the user's own device as the acceptance test for a header or logo change. Do not describe the change as done from settings, a source file, or live code alone when the visible render still differs.

- Stop repeating the same setting pass when settings, the source file, and live code all agree but the render still differs. Name the hypotheses you have not yet examined instead of running the same checks again.

- Pause after a second failed verification pass on the same appearance and report what you verified and what remains unexamined. Ask the user whether to try a named different hypothesis or to set the change manually.

- Do not apply a fallback that changes appearance on other pages without the user's explicit approval for that fallback. Explain the risk of the fallback on light pages before you ask for approval.

- Report a check done only in an editor preview or through an editor choice as preview only. Do not present a preview check as a live verification.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask one clear question for a missing fact instead of working around the gap with invented copy.

- Size each image to its display size and use WebP before upload, load only the hero image eagerly, and lazy load images below the fold.

- Split a large site change into small approved steps so each step can be verified live before the next one starts.
