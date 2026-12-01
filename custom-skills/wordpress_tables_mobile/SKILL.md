# WordPress Tables on Mobile

## Wrap every table in a figure

- Put every table inside a figure element with class wp-block-table before you publish it.

- Wrap a table by hand when a draft converter or a paste leaves it bare, because a bare table overflows a 360 pixel phone screen and shifts the whole page sideways.

- Count figures and tables in the live HTML and confirm the two counts match before you call the install done.

## Style tables so text never breaks mid-word

- Set table layout to auto on tables inside the figure so each column fits its longest content instead of splitting the width evenly.

- Set white space to nowrap on table header and data cells with padding 10 pixels 14 pixels and font size 14 pixels so words and numbers stay whole.

- Give the table a minimum width of 560 pixels and give the figure horizontal overflow auto so a wide table scrolls inside its own figure on a phone.

## Mobile rule for the Garuda blog (owner decision 1 Dec 2026 ~17:22, round 2 — replaces the 16:38 round-1 rule)

- On phones (max-width 767px) Garuda blog tables scroll horizontally inside their figure AND wrap to 2–4 words per line. The live Customizer Additional CSS block is:

  - figure.wp-block-table { overflow-x: auto; -webkit-overflow-scrolling: touch; }
  - figure.wp-block-table table { table-layout: fixed; width: 100%; min-width: 560px; }
  - figure.wp-block-table th, figure.wp-block-table td { padding: 10px 8px; font-size: 15px; white-space: normal; overflow-wrap: break-word; min-width: 150px; }
  - The same three rules also apply to table.has-fixed-layout (its desktop nowrap rule is more specific than the plain mobile rule, so without the has-fixed-layout lines those tables would not wrap at all on phones).

- Desktop rules are unchanged (nowrap + auto layout).

- Why round 2 exists: round 1 used `width: max-content`, which sizes each column to its full content — cells stayed on ONE line (4–10 words per line), so the rule delivered scrolling but no wrapping. `width: max-content` must NEVER be used when wrapping is wanted. Round 2 caps the table at min-width 560px with fixed layout, so a 3-column table is ~186px per column and text wraps.

- Verified live at a true 360px viewport on 1 Dec 2026 (article "Halaman Duplikat Search Console", post 53606): table 560px in a 312px figure (scrollable), page does not shift sideways (document scrollWidth 360 = innerWidth 360). Words per visual line per cell: every full line is 2–4 words; the only 1-word lines are single-word cells (Artinya, Tindakan, Biarkan) and last-line remainders of wrapped cells (canonical; pun; benar). Desktop 1280px: table renders exactly as before (1371px, nowrap, 1 line per cell) — the changed rules sit inside the ≤767px block and cannot apply there. Note: at 1280px the page can shift sideways 38px, caused by the header bottom-bar marquee ticker (DIV.cs-header-bottombar__marquee-item), NOT by the table — pre-existing, needs a separate decision if the owner wants it fixed.

## Apply table CSS in every render path

- Put the same table rules in the Customizer Additional CSS for the non AMP view and in the Mobile Theme custom code for the AMP view when the site serves both, because neither place reaches the other.

- Check the rules in both live variants after you save them and do not call the fix done from one variant alone.

## Verify live at 360 pixels

- Fetch the live page with a mobile Android user agent and check the HTML itself, because a desktop view plus an editor preview can hide a mobile only fault.

- Confirm each table scrolls inside its figure, no word breaks in the middle, and the page does not shift sideways at 360 pixels.

## Available connectors

- Use the connector search tool to find other connectors and the skill search tool to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with the custom connector setup skill, or build a custom connector.

## Alternatives for better results

- Replace a very wide table with a shorter summary table plus a link to the full data when the full table still reads poorly on a phone.
