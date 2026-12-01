# Apply the Blog Paragraph Rule

## The rule (canonical — approved by the site owner 2026-11-09)

This is the ONLY version of the rule. It supersedes every older version (2026-11-03 "1 kalimat per paragraf", "pendek boleh 2, panjang tetap 1", and any text that still says "10 kata ke atas = panjang"). If any other file states a different version, THIS version wins — fix that file.

- A body paragraph holds AT MOST 2 sentences.

- TARGET: 20–25 words per body paragraph (panduan ritme; aturan gabung dipulihkan 26 Nov 2026 — lihat di bawah).

- Sentence lengths: SHORT = 1–9 words, MEDIUM = 10–14 words, LONG = 15 words or more.

- DIPULIHKAN 26 Nov 2026 (keputusan user "Iya lakukan ini..." — mengembalikan aturan gabung yang dicabut 14 Nov 2026): aturan MERGE berlaku lagi — dua paragraf 1 kalimat yang berurutan, keduanya PENDEK/SEDANG (≤14 kata) dan gabungannya ≤26 kata, WAJIB digabung menjadi satu paragraf 2 kalimat bila masih satu ide. Bila kedua kalimat itu jelas beda ide, laporkan sebagai pengecualian (seperti kutipan verbatim) alih-alih memaksakan gabung.

- A LONG sentence (15+ words) stands alone in its own paragraph. Never merge a SHORT or MEDIUM sentence with a LONG sentence.

- SPLIT a sentence above about 25 words at a natural boundary (a comma or a joining word) WITHOUT changing any word or fact. Leave it unchanged and report it when no natural boundary exists.

- Aim for sentences of 12 to 20 words, average 12 to 18 across the article.

## Never touched

Apply the rule to body paragraphs only. Never touch: FAQ blocks, lists, tables, captions, methodology boxes, glossary, references, CTA, images, links, SEO fields. Verbatim quotes stay verbatim — report a long quoted sentence instead of splitting it.

## Count sentence openings by hand

- Count the first word of every sentence in the new body prose by hand, because the checker does not check openings and a checker result of 0 violations is not proof that the openings pass.

- Keep the same opening to at most 2 times in body prose and at most 3 times in list items, and count only the new text when you check a refresh or a partial edit.

- Recount every body prose opening after every wording change, before you send the text to install or to QC, because a single word replacement can fix one repeated opening and create another one.

- When you replace a repeated opening, check the count of the replacement word too, and vary the opening instead of swapping one repeated word for another repeated word.

## Verify with the script — never by eye, never by the writer

- After writing or editing a draft, run the checker: `python3 ~/workspace/cek-aturan-paragraf.py <draft.md or live URL>`

- The checker counts sentences and words per paragraph and reports: (1) sentences above 25 words; (2) paragraphs above 2 sentences; (3) pairs of consecutive 1-sentence paragraphs that must be merged (both ≤14 words, combined ≤26 words — the merge rule, restored 26 Nov 2026).

- The checker does not report repeated sentence openings, so add your hand counted opening result to the publish brief beside the checker result.

- A draft is NOT ready to publish until the checker reports 0 violations (excluding reported exceptions: verbatim quotes and exempt boxes) and the hand counted openings are within the limit.

- The writer NEVER certifies their own draft. The parent (or a different agent) runs the checker and verifies the counts independently before any publish task starts. A claim of "0 violations" without the checker's output is not accepted.

- The publish brief must state the checker's result (paragraphs counted, violations remaining: 0). If the brief has no checker result, do not start the publish.

- Apply the same rule to every article on every site unless the user orders a different rule for that article.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user which paragraph to keep when a merge would change the approved wording or the facts in the article.

- Work through one article at a time and verify it live before you start the next article in a rollout queue.
