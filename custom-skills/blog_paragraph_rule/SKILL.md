# Apply the Blog Paragraph Rule

## The rule (canonical — approved by the site owner 2026-11-09)

This is the ONLY version of the rule. It supersedes every older version
(2026-11-03 "1 kalimat per paragraf", "pendek boleh 2, panjang tetap 1",
and any text that still says "10 kata ke atas = panjang"). If any other
file states a different version, THIS version wins — fix that file.

- A body paragraph holds AT MOST 2 sentences.
- TARGET: 20–25 words per body paragraph (panduan ritme, bukan
  paksaan gabung — sejak 14 Nov 2026 tidak ada lagi aturan gabung).
- Sentence lengths: SHORT = 1–9 words, MEDIUM = 10–14 words,
  LONG = 15 words or more.
- DICABUT 14 Nov 2026 (perintah user "Kita cabut aturan itu ya.."):
  aturan MERGE dihapus — dua paragraf 1 kalimat BOLEH berdiri
  berurutan, berapa pun pendeknya (burst diizinkan, prinsip random).
- A LONG sentence (15+ words) stands alone in its own paragraph. Never
  merge a SHORT or MEDIUM sentence with a LONG sentence.
- SPLIT a sentence above about 25 words at a natural boundary (a comma
  or a joining word) WITHOUT changing any word or fact. Leave it
  unchanged and report it when no natural boundary exists.
- Aim for sentences of 12 to 20 words, average 12 to 18 across the
  article.

## Never touched

Apply the rule to body paragraphs only. Never touch: FAQ blocks, lists,
tables, captions, methodology boxes, glossary, references, CTA, images,
links, SEO fields. Verbatim quotes stay verbatim — report a long quoted
sentence instead of splitting it.

## Verify with the script — never by eye, never by the writer

- After writing or editing a draft, run the checker:
  `python3 ~/workspace/cek-aturan-paragraf.py <draft.md or live URL>`
- The checker counts sentences and words per paragraph and reports:
  (1) sentences above 25 words; (2) paragraphs above 2 sentences.
  (Sejak 14 Nov 2026 checker TIDAK LAGI melaporkan pasangan paragraf
  yang harus digabung — aturan gabung dicabut.)
- A draft is NOT ready to publish until the checker reports 0
  violations (excluding reported exceptions: verbatim quotes and
  exempt boxes).
- The writer NEVER certifies their own draft. The parent (or a
  different agent) runs the checker and verifies the counts
  independently before any publish task starts. A claim of
  "0 violations" without the checker's output is not accepted.
- The publish brief must state the checker's result (paragraphs
  counted, violations remaining: 0). If the brief has no checker
  result, do not start the publish.
- Apply the same rule to every article on every site unless the user
  orders a different rule for that article.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user which paragraph to keep when a merge would change the approved wording or the facts in the article.

- Work through one article at a time and verify it live before you start the next article in a rollout queue.
