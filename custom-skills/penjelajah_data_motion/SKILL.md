# Penjelajah Data Motion

## Build the motion without JavaScript

- Build every visible element as plain HTML and CSS, because WordPress removes script tags when a Custom HTML block is saved and anything that only JavaScript can show stays invisible.

- Write each bar width directly in the HTML with an inline style, such as width 36.8 percent, and never set a bar width from JavaScript or from a CSS rule that starts at zero and waits for a script.

- Write each final number as plain text in the HTML, and never put a number only in a script variable or only in an animated counter that starts at zero.

- Build a year toggle with hidden radio inputs plus labels plus checked sibling selectors in CSS, with both year panels present in the HTML and the current year checked by default.

- Set every text colour explicitly in the motion CSS, because a theme heading colour can override an inherited white and leave a dark heading on a dark background.

- Keep the container at full width with a maximum of 720 pixels, let the counter cards wrap, and stack them at 560 pixels or less so the motion reflows on a phone.

- Leave the source line out of the motion, because the sources already live in the article Referensi list.

## Add the credit and the embed box

- Put one credit line inside the motion in the form of the article title followed by the site name as a link.

- Link the site name to the site homepage for a Garuda Citizen motion and to the article itself for a Sora motion, following the rule the user set for each site.

- Put an embed box directly below the motion with a readonly textarea holding the complete motion code and a copy button that uses an inline onclick handler, and use no script block for the copy action.

- Give the embed box no heading and no explanatory paragraph, and keep the code in the textarea identical to the motion installed on the page.

## Verify live before calling it done

- Check the live page twice and confirm the bars, numbers, toggle panels and credit are all visible with no script present on the page.

- Click each year pill on the live page and confirm both panels show the correct numbers, then confirm the copy button reports that the code was copied.

- Check the motion at 360 pixels and confirm no text is cut off and no bar is hidden, then report the live check before you describe the motion as finished.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use a static infographic only for a map, a genuine interface screenshot or a real photo, and check that its text still reads at 360 pixels before you publish it.

- Keep the older seven slide motion out of a new article, because the Penjelajah Data motion replaces it rather than sitting beside it.