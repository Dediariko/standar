# List of Domains Article Standard — list-of-domains.org

> **Catatan untuk pemilik (bahasa Indonesia):** standar ini mengadopsi Standar Penulisan Bongda v1.12 (`~/workspace/your_files/standar-penulisan-bongda.md`, dibaca penuh 2 Desember 2026) sebagai dasar, dengan ciri khas dan penyesuaian niche domain. Pilot Bongda tanpa pra-gate QC (putusan 1 Desember 2026 ~21:01) **DIPERLUAS ke List of Domains 2 Desember 2026 ~02:17 ("Sama seperti Bongda")**: tidak ada lagi gate draf / gate live sebagai penahan terbit; artikel dipasang langsung, QC memeriksa sesudah terbit dan menerbitkan daftar perbaikan (pilot 1 bulan, evaluasi ~1 Jan 2027). Perbedaan yang disengaja dari Bongda dicatat eksplisit di tiap bagiannya ("LoD differs from Bongda: …").

## 0. Status, scope, and source

- **Version: v1.4 — 5 December 2026.** See §19 (Changelog) for history and the rules for changing this file.
- **Document:** the single master file for List of Domains article rules. Created 2 December 2026 on the owner's order: "Untuk standar artikel list of domains, kita adopsi standar Bongda" + "Namun, saya ingin ada ciri khas dan penyesuaian dengan Niche" + "Kita buat MD sendiri.."
- **Base:** Bongda Article Standard v1.12 (2 December 2026). Every section below starts from the Bongda rule and states the LoD adaptation. Where this file and the Bongda file disagree, **this file governs List of Domains**.
- **Site:** https://www.list-of-domains.org — Blogger, custom domain. Articles are **in English**, independent, **NOT a registrar, NOT a domain seller, NOT affiliated with any registrar or registry**. Position: "The independent, plain-English guide to domain names."
- **Language:** English (plain English). This standard is written in English; examples are in English.
- **QC boundary (binding):** List of Domains follows the **no-pre-gate pilot** (owner decision 2 Dec 2026 ~02:17, "Sama seperti Bongda", extending the Bongda pilot of 1 Dec 2026 ~21:01). No draft gate / live gate holds back publishing — articles publish directly; QC checks published articles afterwards and issues a prioritised fix list. Pilot 1 month, evaluation ~1 Jan 2027. The §13.2 tools (checker, counter, verifier) remain the room's pre-publish self-checks; QC verdicts no longer block publishing. See §13.
- **Final test:** the owner's judgement on their phone — the article feels human and dependable, or it does not. That decides, not a checker score.

---

## 1. Three principles — non-negotiable

1. **The goal is NOT passing the checker.** The checker is a measuring tool and a safety net for catching verbatim copies — not the goal. Fixing a sweep finding must be a genuine rewrite (new angle, new structure, or new information) — not word-shuffling to push a difflib/LCR number under a threshold. A sentence that cannot be honestly rewritten must be dropped or re-angled.
2. **Added value is mandatory.** Before a draft is written, the brief MUST answer in one sentence: what does this article add that no other article on the internet has? If there is no answer, the article is not written. That added-value sentence is written AFTER the draft is finished — its answer must be proven by the draft that exists, not promised before the body exists.
3. **Keep the LoD voice.** A new format must NOT replace the LoD voice with another writer's voice. Only the technique or structure that fits is taken from outside; the LoD voice and feel stay.

**Human Writing Thesis (FINAL 16 Nov 2026):** human writing and valuable writing come from the same source — the writer's own experience and judgement. **If the writer's name and the site's name were swapped and the article still felt the same — the article is not yet human and not yet valuable.**

---

## 2. Voice and regime — what LoD uses, what it does NOT

### 2.1 The LoD regime

LoD uses the **plain-English practitioner guide** regime: neutral, sourced per number, quotable — written by a practitioner who has actually done the checks. One article, one regime; mixing regimes is a format error.

- **Voice:** a calm, direct, honest practitioner. The reader is addressed as **"you"**. The writer speaks as **"I"** — "I have priced .ai names at half a dozen registrars before recommending one." **LoD differs from Bongda:** Bongda forbids the first-person practitioner persona (§2.2 of the Bongda standard: no "I", authority replaced by evidence and numbers). LoD **uses** it deliberately: the "I" is the practitioner who ran the checks, and every "I" claim must be backed by a check the reader can repeat (§9). An "I" without a check behind it is an empty claim.
- **Every important claim closes with checkable proof** — a number, a step, or a source the reader can verify. If there is no checkable proof, do not write the claim — write the honesty instead (§8).
- **Open honesty about gaps:** data gaps are disclosed, not papered over. If a number cannot be found from a quotable primary source, the absence of a source is written as the answer — in the FAQ. What is not yet verified is recorded honestly as TO-VERIFY in the draft/package as a working note (§12) — but TO-VERIFY **must never appear live** (see §12).

### 2.2 What LoD does NOT use

| Element | In LoD |
|---|---|
| Definitional openings ("X is…") | **NO.** The opening is a first-person scene or a direct answer (§3), never "X is…". |
| Commercial / affiliate CTA at the end of an article | **NO.** No "register now" CTA. The article ends with a decision and a checklist, not a sales push. |
| "In the digital era" and the other 20 banned clichés | **NO** in prose (§7.1). |
| A label announcing the content ("This article will discuss…", "Our position is:") | **NO.** Position, conclusion, and structure are stated directly, not announced. |
| Hiding the cost | **NO.** Price, time, and risk are written honestly, including the unpleasant ones (§7.3). |
| A real person's domain or email as an example | **NO.** Examples use `example.com` and `you@example.com` only (§10.1a, §10.6). |
| A sentence disclosing AI help, anywhere | **NO** — in the body, FAQ, References, anywhere (§7.1). |
| The line "Main image: AI illustration." | **NO** (owner decision 26 Nov 2026). LoD captions never carry that line. |

### 2.3 LoD style markers

1. **Opening scene with a direct answer** — see §3 (a first-person scene that names the trade-off, then the answer). Not a long theory, not "In the digital era…".
2. **Concrete numbers + named sources in every important claim** — price, renewal, fee, percentage, count, year, registrar name, registry name. Minimum 3 concrete numbers per article. A number without a source is forbidden (§9).
3. **Rhythm: short punchy sentences beside longer ones** — very short sentences beside winding ones — but still inside the §6 limits (max 25 words/sentence).
4. **Correcting a common misunderstanding** — one misunderstanding the reader genuinely believes per article, named explicitly, then replaced with the correct frame + a named example (e.g. "That doubling is not a trick and not a mistake. Anguilla sells .ai only in two-year blocks.").
5. **Structure + closing of its own** — the §3 frame; the closing is a practical checklist ("Before You Buy" / "Before You Register") plus the one-line disclaimer; FAQ → Methodology → References.
6. **"RANDOM" device** — style, paragraph structure, and rhythm are not patterned: devices are used in clusters in one section then disappear for paragraphs; two sections that feel like twins must have one of them changed. Do not spread devices evenly and neatly like a template.

---

## 3. Article structure

The standard order of a List of Domains article:

1. **Title (Blogger post title field)** — the SEO title exactly (§5). Do NOT paste the draft's H1 title line into the body — the title already lives in the title field.
2. **Opening — a first-person scene, 3 short paragraphs.** Paragraph 1: a concrete scene with a named trade-off ("A founder showed me a checkout page for a .ai name last month. The .ai domain cost on it looked fair until the total doubled at payment."). Paragraph 2: the correction or the answer in one breath ("That doubling is not a trick and not a mistake."). Paragraph 3: the writer's standing ("I have priced .ai names at half a dozen registrars before recommending one.") + what the article delivers. The opening must carry the focus keyword and a specific fact, scene, or question.
3. **"In Short" — a bullet summary, 5 bullets.** Each bullet is one key fact of the article (with source + year where it carries a number). This is LoD's summary form. **LoD differs from Bongda:** Bongda's Summary is 3-element prose (max 3 sentences, §3 of the Bongda standard). LoD uses the 5-bullet "In Short" list instead — it is a list (3× opening limit, §6.1), not prose.
4. **Body sections (H2)** — each section answers ONE question completely. H2s are user questions where natural ("How much does a .io domain cost per year?"); data H2s stay statements — do not force them into questions. Numbered facts/sections use numbered H2s ("1. Two Years Is the Minimum, Every Time"). H2s contain NO links.
5. **One finding = one table/chart + one concluding sentence:** each findings section (H2) is closed by ONE bold concluding sentence (1 sentence, its own paragraph) — or, where the section is a table, by the sentence under the table that states what the table means. The conclusion states the MEANING of the finding (implication / comparison / surprise), not a word-for-word repeat of the numbers. One conclusion per findings H2; if one H2 holds two equally strong findings, split the H2. Text around a table/chart must INTERPRET, not repeat the numbers: the body sentence that accompanies a table MUST carry a relation between numbers that is not visible in the table, a correction of a common assumption, or an implication. ONE key number per table MAY appear in prose as an anchor, as long as the prose does not copy the table's contents in bulk — copying >50% of a table's cells word for word is forbidden. An anchor number must carry interpretation in the same sentence or the next.
6. **"Before You Buy" / "Before You Register" — the practical close.** A checklist of 4–5 checks the reader runs before paying (see §10.6 rule 6 for the checklist card form). Then the one-line disclaimer, verbatim (§7.3): "This article is general information, not legal advice." This is NOT a re-summary of "In Short".
7. **"What This Data Does Not Say" (for data/numbers articles):** a limits section BEFORE the FAQ, holding ONLY verified limits, minimum 2 limits; if no verified limit exists, write "no limit found" explicitly — do not invent a limit. Length 3–5 paragraphs. A limit that affects the article's STRONGEST claim must be named in the same paragraph as that claim, not only in this section. **LoD differs from Bongda in placement:** Bongda puts this section before the FAQ (§3 of the Bongda standard); LoD keeps the same placement.
8. **Frequently Asked Questions** — FAQ answers questions from SERP/PAA/forums that the body has not yet answered. Count follows the research (§8); the two model articles use 5.
9. **Methodology — KEPT in LoD.** **LoD differs from Bongda:** Bongda v1.2 (owner decision 2 Dec ~00:02) DELETED the Methodology section from its articles. LoD **keeps** it. Methodology states, in 2 paragraphs: which sources the numbers came from and on what dates they were read ("Prices come from DomainTyper's six-registrar table and TLDMath's eight-registrar table, both read 27 November 2026."). Registrar prices move without notice, so the Methodology also states that checkout stays the final authority. Methodology paragraphs are prose (counted in the opening count, §6.1).
10. **References** — complete sources, ONLY for material drawn from primary sources (§9.2); common knowledge needs no Reference. LoD format (from the verified packages): `- Source Name, "Title." raw URL` — source name, quoted title, then the raw URL as plain text. Internal LoD references use the full `https://www.list-of-domains.org` URL. 0 links to articles not yet published; 0 markdown links left in the body HTML. Every Reference entry must be used/mentioned in the body; every primary-source claim must have its entry.

**Special LoD rules:**

- A draft **MUST NOT** carry a "Contents" section inside the body.
- **Anticipate the reader's objection:** each article MUST anticipate 1–2 natural reader objections and answer them with data in the body (not only in the FAQ). The objection is written as the reader's sentence ("But isn't that just a trick?", "So the cheapest first year wins?") then answered with numbers + source.
- **Negative findings are reported, not hidden:** if the data shows NO difference, NO correlation, or an insignificant gap, report it as it is. Do not polish it into a claim and do not drop it quietly.
- **Domain risk is named where it applies:** every article names the domain-specific risks that apply to its topic — lapse/recovery cost, premium renewal, registry/sovereignty risk, two-year minimums, transfer rules (§9.4). A buying article that never mentions what can go wrong is incomplete.

---

## 4. Focus keyword + SEO title + keyword occurrences

The owner's standard rule (28 Nov 2026). Applies to every LoD article.

### 4.1 Focus keyword is set FIRST, from research

- **Keyword = a term people actually search, with search demand.** Set at the start of planning, from research — NOT from the title.
- **The title is DERIVED from the keyword, NOT the other way round.** The title must carry the keyword verbatim.
- **NEVER invent a keyword from the title's words.** A phrase that exists only in the title, proposed to replace the keyword people actually search, is wrong — nobody searches that phrase. Such a change is cancelled entirely. The correct keyword stays the one people search.
- **If the title does not carry the keyword, change the TITLE (not the keyword).** For an article ALREADY LIVE, changing the title/slug = changing the URL + redirect + re-gate: needs the owner's decision, never decide alone.
- **Secondary keywords** may be noted in the draft header, but there is only ONE focus keyword per article.

### 4.2 Slug = focus keyword

- The SEO slug = the focus keyword in slug form: **lowercase, spaces → hyphens (-), no added words, no numbers/years.**
- **LoD note — leading dots:** TLD keywords start with a dot (`.io`, `.ai`). The dot is dropped in the slug: focus keyword ".io domain pros and cons" → slug `io-domain-pros-and-cons`; ".ai domain cost" → `ai-domain-cost`. The dot is a TLD marker, not part of a slug.
- **The slug does NOT follow the title** — the title is derived from the keyword and must carry it, but the slug is only the keyword itself.
- Enforced at the draft gate (slug in the draft header must = keyword in slug form) and at install (slug is filled from the keyword, not from the title). An ALREADY LIVE article whose slug is not the keyword needs the owner's decision before the slug is changed (changing a slug = changing a URL + redirect).
- Correct LoD examples: `io-domain-pros-and-cons`, `ai-domain-cost`, `country-code-domains`, `domain-renewal-prices-why-second-year`.
- Wrong examples: slug `io-domain-pros-and-cons-2026` (added year) — WRONG. Slug `io-pros-cons` (not the keyword) — WRONG.

### 4.3 Meta description and Search Description (Blogger)

- **Meta description 140–160 characters, 1–2 sentences, MUST carry the focus keyword verbatim** (not just the topic).
- **Blogger has no Excerpt column — the Search Description IS the excerpt equivalent.** The Search Description field (max 150 characters) is filled with the meta verbatim when the meta is ≤150 characters. When the meta is 151–160 characters, use a **faithful cut**: the same words in the same order with the same punctuation, cut to fit 150 — never reworded, never re-punctuated. Precedent: the .io article, meta 155 characters → Search Description 145 characters, a faithful cut of the same sentence.
- Every install package MUST carry the step "fill Search Description with the meta verbatim (or the faithful cut)" and verification MUST check the Search Description from the fresh feed before the article is declared finished.
- **A stale feed is not proof the Search Description is empty** — check the live post's Search Description from the fresh feed JSON before declaring it missing.

### 4.4 Keyword occurrences — where mandatory, where too much is forbidden

| Place | Rule |
|---|---|
| SEO title | MANDATORY, verbatim (§5) |
| Opening paragraphs | MANDATORY, **exactly 1×** in the opening. Opening = the 3 opening paragraphs before the first H2. The canonical checker flags a focus keyword **≥2× in the opening as a finding** (with 1× free) — so a second occurrence in the opening is a violation. |
| Slug | MANDATORY — slug = keyword (§4.2) |
| Image alt | MANDATORY — keyword in the featured alt and the infographic alts |
| Meta description | MANDATORY, verbatim (§4.3) |
| H2 | Keyword verbatim in **1 main H2**, plus its variation in **1–2 other H2s** where it fits. Not in every H2 — that looks patterned and bothers the reader. Where the keyword fits naturally in an H2, use it; where forced, do not. |
| Body (outside the opening) | Do not chase a percentage — use the keyword naturally, roughly **once every 150–250 words**, the rest synonyms and variations. A guide only: about **1% of body words** is enough — **not a pass/fail condition**. Do not stuff the keyword for a number — that breaks §7 (AI patterns) and harms readability. Placement is measured with grep over the draft (lowercase, exact phrase): title / slug / opening sentence / first paragraph / count of H2s carrying the keyword / total occurrences in the file. |
| References | The keyword may appear where it is genuinely the source's name or part — not a place to stuff the keyword. |

### 4.5 LoD examples — right and wrong

**Right — ".ai Domain Cost: 5 Proven Ways to Pay Less" (42 characters):**
- Focus keyword: `.ai domain cost`. Title carries the keyword verbatim (".ai Domain Cost"). Slug = `ai-domain-cost`. Meta 159 characters carries the keyword verbatim. Opening carries the keyword 1×. Alt featured carries the keyword.

**Right — ".io Domain Pros and Cons: 5 Proven Checks to Buy Smart" (54 characters):**
- Focus keyword: `.io domain pros and cons`. Title carries it verbatim. Slug = `io-domain-pros-and-cons`. Meta 155 characters carries it verbatim. Search Description 145 characters, faithful cut.

**Wrong:**
- Title "5 Proven Ways to Pay Less for a Domain" — does not carry the keyword verbatim (".ai domain cost" is gone) → change the TITLE, not the keyword.
- Slug `ai-domain-cost-2026` — not the keyword → WRONG.
- Opening carries the keyword 2× → checker finding on the opening.
- Meta "Five proven ways to pay less for your next domain." — does not carry the keyword → WRONG, even though the length fits.

---

## 5. Title rules — complete

### 5.1 An SEO title MUST carry 4 elements

Every SEO title **MUST** carry all four elements, total **≤60 characters**. Checked at the draft gate (title in the draft header must carry all four elements + length verified in Python) and at install.

| # | Element | Definition | How to check |
|---|---|---|---|
| 1 | **NUMBER** | The count of items / ways / steps in the article. **The title number = the content count, exactly.** If the content count changes, the TITLE CHANGES. | Count the content items (numbered steps / numbered facts / options) and match them to the title number. |
| 2 | **POWER WORD** | An enticing / benefit word — a word that makes the title feel promising and worth clicking. See §5.2. | The title must carry at least 1 power word from the §5.2 working list. A title without a power word = FAIL. |
| 3 | **FOCUS KEYWORD verbatim** | The keyword exactly as set at the start (§4.1), spelling and words unchanged. | Grep the keyword phrase in the title (lowercase, exact phrase). |
| 4 | **PROMISE** | The result / benefit promised to the reader — what the reader gets after reading. | The title must carry a promise phrase (§5.3). The promise must be provable by the article's content. |

### 5.2 Power word — list, function, position, examples

**Function:** a power word is an enticing/benefit word — it tells the reader *how* this article helps them (fast, proven, easy, trusted) before they read a single sentence. Without a power word, a title is only topic + number — flat and promising nothing.

**Position:** a power word usually sits beside the number or beside the promise — LoD pattern: "5 **Proven** Checks to…", "5 **Proven** Ways to…". The exact position is free as long as the title still reads naturally to a human — not a stiff keyword paste.

**Source of the list:** no official power-word list has been set by the owner — the list below is a **working list** carried from the Bongda Wave 1 titles that passed. A working list, not an official list — if the owner sets an official list, that list governs.

| Power word | Meaning / function | LoD example |
|---|---|---|
| Proven | Proven — already tested | ".io Domain Pros and Cons: 5 **Proven** Checks to Buy Smart" |
| Fast | Fast | "How to Check Domain Age: 5 **Fast** Ways to Verify First" |
| Easy | Easy | (not yet used in LoD; may be used) |
| Quick | Fast / short | (not yet used in LoD; may be used) |
| Simple | Simple | (not yet used in LoD; may be used) |
| Safe | Safe | (not yet used in LoD; may be used) |
| Trusted | Trusted | (not yet used in LoD; may be used) |
| Key | Key / important | (not yet used in LoD; may be used) |
| Complete | Complete | (not yet used in LoD; may be used) |
| Ultimate | Most complete / definitive | (not yet used in LoD; may be used) |
| Best | Best | (not yet used in LoD; may be used) |

**Right example:** ".ai Domain Cost: 5 Proven Ways to Pay Less" — number 5 + power word "Proven" + keyword ".ai Domain Cost" + promise "to Pay Less".
**Wrong example:** ".ai Domain Cost: 5 Ways" — **no power word, no promise** → FAIL, even though the length fits. Fix it to "5 Proven Ways to Pay Less".
**Wrong example:** "Domain Cost Compared" — no number, no power word, no promise → FAIL.

### 5.3 Promise — the result/benefit promised

The promise is the result phrase at the end of the title — what the reader gets. LoD promises: "to Buy Smart", "to Pay Less". A promise must **be provable by the article's content** — a promise "to Buy Smart" must be answered by the body with checks that genuinely make the reader buy smart; a promise "to Pay Less" must be answered with ways that genuinely cost less. A promise the content does not prove is an empty claim (§7).

### 5.4 Title number = content count — must match exactly

- The title number = the count of items/ways/steps in the content.
- **If the content count changes, the TITLE CHANGES.** Count the numbered steps / numbered facts / options in the body and match them to the title number before the draft is declared ready.
- How to check: count the numbered steps/facts/options in the body and match them to the title number before the draft is declared ready.

### 5.5 Install rules for titles

- The title in the Blogger post title field = the SEO title exactly (character for character).
- **Do not paste the draft's H1 title line into the body** — the title already lives in the title field.
- If a title is changed after publishing, that changes the URL only if the slug changes too — see §4.1/§4.2 (needs the owner's decision).

### 5.6 Note on "UPDATE + year"

- "UPDATE + year" is NOT a substitute for any of the 4 title elements. If an LoD title uses "UPDATE 2026", all four elements are still mandatory and the total is still ≤60 characters.
- Statistics articles use a title with the edition year (frozen-edition rule, §9) — that is a context exception, not an exception to the 4 elements for guide articles.

---

## 6. Paragraphs and sentences — canonical rules

Canonical rules (approved by the owner 9 Nov 2026; the only version in force; replaces the old "1 sentence per paragraph" and "10 words and up = long" versions). Apply to every LoD article unless the owner orders a different rule for that article.

- **One body paragraph, max 2 sentences.**
- **Target: 20–25 words per body paragraph** (rhythm guide).
- **Sentence length:** SHORT = 1–9 words, MEDIUM = 10–14 words, LONG = 15 words or more. Aim for sentences of 12–20 words, average 12–18 words per article.
- **A LONG sentence (15+ words) stands alone** in its own paragraph. Never combine a SHORT/MEDIUM sentence with a LONG sentence.
- **MERGE rule:** two consecutive 1-sentence paragraphs, both SHORT/MEDIUM (≤14 words) whose combination is ≤26 words, **MUST be merged** into one 2-sentence paragraph when they are still one idea. When the two sentences are clearly different ideas, report it as an exception (like a verbatim quote) — do not force the merge.
- **Split sentences above ~25 words** at a natural boundary (comma or conjunction) WITHOUT changing a single word or fact. If there is no natural boundary, leave it and report it.
- **1–2 word paragraphs are VALID and EXPECTED** as punches. Example: "Flat." "Costly." Punch paragraphs are used sparingly, scattered irregularly — not in every section. **Exception to the merge rule:** two consecutive punch paragraphs MAY stay separate — no mandatory merge — if they still read well. If they do not read well, merge them.
- **One sentence is never split across two paragraph blocks.** One sentence = one paragraph block; do not cut a sentence in the middle and continue the cut as a new paragraph.
- **No `<br>` between sentences inside one paragraph.** Sentences inside one paragraph are separated by a plain space, not a `<br>` tag.
- **What this rule does NOT touch:** FAQ, lists, tables, captions, glossary, References, CTA, images, links, SEO fields. Verbatim quotes stay verbatim — report a long quoted sentence, do not split it.
- **A question sentence as a transition — ALLOWED, sparingly:** one question sentence per section, as a transition title or paragraph opener. If every H2 opens with a question, that is a new pattern and must be broken (RANDOM device, §2.3).

### 6.1 Sentence openings — count by hand

- **The same opening max 2× in prose, max 3× in list items.** Count the first word of every sentence in the NEW prose by hand — the checker does NOT check openings, and a checker result of 0 violations is NOT proof the openings pass.
- **Combined method (binding):** prose covers the opening paragraphs AND the Methodology paragraphs AND the FAQ answers. Lists (In Short bullets, Pros/Cons bullets, Before-You-Buy checklists) are counted as list items (3× limit), not prose.
- **Excluded from prose:** navigation pointer sentences ("Read also:" / "See also:" / "Learn more:" / "Read:").
- **Stem = the FULL first token, punctuation attached:** "Order," ≠ "Order", but "No." = "No" (sentence-end marks . ? ! " are stripped). Checker comma findings are advisory — they must be adjudicated; a gate report must disclose both counts when the stripped reading crosses the limit.
- **Recount openings every time the wording changes**, before the text is sent to install or to QC — one word replacement can fix one repetition and create another. When replacing a repeated opening, also check the count of the replacement word.
- **Canonical checker opening-phrase check:** opening = the 3 first prose paragraphs before the first H2. FINDING: 2–3-word n-gram ≥2× in the opening, focus keyword ≥2× with 1× free. Applies to NEW drafts only — already-published articles are not touched. Gap: a draft with no paragraph before the first H2 ("OPENING NOT DETECTED") is skipped — the In Short bullets are not checked as prose.

### 6.2 Verification — not by eye, not by the writer

- After writing/editing a draft, run the checker: `python3 ~/workspace/cek-aturan-paragraf.py <draft.md or live URL>`. The checker reports: (1) sentences above 25 words; (2) paragraphs above 2 sentences; (3) consecutive 1-sentence paragraph pairs that must be merged.
- **A draft is NOT ready to publish before the checker reports 0 violations** (except reported exceptions: verbatim quotes and exempted boxes) AND the manual opening count is within limits.
- **The writer NEVER certifies their own draft.** The parent (or another agent) runs the checker and verifies the counts independently before the install task starts. A claim of "0 violations" without checker output is NOT accepted.
- The publish brief MUST state the checker result (paragraphs counted, violations remaining: 0). If the brief does not carry the checker result, do not start the install.
- **Counts that are quoted MUST be sequential counts with an explicit error per item** — parallel counting runs can silently fail on some items without error. Do not use parallel runs without a per-item error report.

---

## 7. Human writing / anti-AI

Human Writing Standard FINAL 16 Nov 2026. Applies to every new LoD article. This standard does NOT measure what tool was used to write — AI may help research, drafting, and counting. What is judged is the text that gets published.

### 7.1 Bans — countable (0 tolerance where stated 0)

1. **Definitional openings** ("X is…") — 0. The opening must carry the focus keyword and bring a fact, a scene, or a specific question. The LoD opening is a first-person scene (§3), NOT "X is…". See §15.
2. **Openings patterned the same as another article** — each article's opening is unique and varied; no two openings share the same pattern.
3. **Template closings** — not the same block in every article ("In conclusion…", a repeated service block + CTA). Each closing differs in form: checklist, question, position, scene, picture of the result.
4. **Cliché phrases** — the 20 banned phrases from the QC audit ("in the digital era", "it is important to note", "it cannot be denied", etc.) — 0 in prose.
5. **Repeated sentence openings** — max 2× prose / 3× list (§6.1).
6. **Generic sentences** — sentences that pass the move-article test (§7.2) — 0.
7. **Repetition of the same phrase/anchor** — especially in nearby paragraphs.
8. **Meta labels announcing content** ("The position of this article:", "The conclusion of this article:", "This article will discuss…") — 0. Position, conclusion, and structure are stated directly, not announced.
9. **A sentence disclosing AI help, anywhere — FORBIDDEN in every article.** No sentence "this article was helped by AI", "written with the help of AI", or any variant — in the body, FAQ, References, anywhere.
10. **A `<p>Main image: AI illustration.</p>` paragraph in the body — FORBIDDEN.** (Owner decision 26 Nov 2026.) LoD never carries that credit line.
11. **Word-shuffling to pass the checker** — forbidden (§1). Sweep fixes must be genuine rewrites.
12. **AI phrases in published text — 0.**

### 7.2 Tests — judged by a human (11 Human Writing tests)

| # | Test | Passes when |
|---|---|---|
| 1 | Move-article test | The sentence only makes sense in this article (names a name, number, date, place, specific event) |
| 2 | Name-swap test | This article could only be written by this site, with this site's experience and position |
| 3 | One-sentence test | There is at least one sentence with a specific experience, observation, or judgement |
| 4 | Frame test | The order of the article's sections is born from its own content and logic, not from a template |
| 5 | Opening test | The opening is tied to a fact or a scene of this article |
| 6 | Take-home test | The reader can name ONE thing they take home, in one sentence, and it is written explicitly |
| 7 | "Why not just Google it" test | There is at least one thing that exists only here: our own data, our own experience, our own position |
| 8 | Honesty test | There is a part that admits a limit, a failure, or a cost (honest not-knowing) |
| 9 | Decision test | There is a sentence stating a choice and its reason, not neutral on everything |
| 10 | Proof test | Every important claim has visible proof (data, table, infographic, media, quote) — a claim without proof is honestly marked as opinion/experience |
| 11 | Completeness test | Every reasonable question about this topic is answered here; the reader need not search another source |

These tests CANNOT be fully automated. The checker and the gate check the bans (§7.1); the tests are checked by humans — the writer, QC, and finally the owner on their phone.

**LoD audit practice:** the audit is done by a reader who is NOT the draft's writer; a checker paragraph result of 0 violations is a necessary condition, not an audit pass; read the whole draft before any part is installed; mark 3+ consecutive 2-sentence paragraphs and sections where every paragraph is the same length; test each paragraph by moving it to another article in your head — rewrite any paragraph that still fits there; real honesty and imperfection must appear in the body, not only in the closing; one firm, reasoned position must exist; open with a scene different from the previous article.

### 7.3 Value bans (high value)

1. **An article without a decision** — 0. One firm position per article.
2. **A list without a choice** — a list of 5–10 things all "important" with not one of them preferred — 0. A list must end with the writer's choice.
3. **Advice that fits everyone** — every piece of advice must name WHO it fits and WHO it does not.
4. **Numbers without source and without date** — 0 in the body (full sources stay in References).
5. **Hidden "costs"** — price, time, and risk are written honestly, including the unpleasant ones.
6. **A place name not generally known must carry its region** — for LoD: a territory/registry region not generally known (e.g. Chagos Archipelago, Anguilla) carries its region when first named ("the Chagos Archipelago, in the British Indian Ocean Territory", "Anguilla, in the Caribbean").
7. **The disclaimer line, verbatim (LoD):** the single sentence "This article is general information, not legal advice." is **verbatim** in every LoD article, placed after the "Before You Buy" / "Before You Register" checklist. **LoD differs from Bongda:** Bongda's three verbatim gambling-disclaimer sentences (§7.3 of the Bongda standard — independence from bet365, trademark, 18+/responsible gambling) do NOT apply to LoD. LoD's one verbatim line is the general-information disclaimer. Do not "fix" this line to lower a difflib score.

---

## 8. Comprehensive and research — "one page answers everything"

LoD concept (from the Bongda rule, owner order 1 Dec ~12:37):

- **"One page answers everything"** — after reading that article, the reader need not open another page about that topic. The article must be more comprehensive, complete, and thorough than anything that has ever existed on the internet about it.
- **Completeness is MEASURED, not claimed.** Before publishing, the writer writes the list of questions a reader might ask — and checks one by one whether all of them are answered in the article. Measure: **count of SERP/PAA/forum questions answered fully / total questions collected.**
- **How to build it (5 steps):** (1) collect all questions (SERP top 10 + People Also Ask + forums + registrar help pages); (2) build the frame from those questions, audit against the 3–5 best articles — every subtopic of theirs must exist + additions they missed; (3) verify every number against a primary source, mark what is not yet verified; (4) write per module, each section answering one question completely; (5) test "one page is enough" + verify as usual.
- **Guard:** completeness is reached through STRUCTURE (sections, tables, lists, troubleshooting, checklists) — NOT long sentences; the paragraph rules (§6) still apply.
- **Complete does not mean long.** A short article may be complete when its topic is narrow and all its questions are answered. What is forbidden is an article that stops halfway — a broad topic, half answers.
- **Added value (§1 item 2) applies here:** one added-value sentence is written AFTER the draft is finished and must be proven by the draft that exists.

---

## 9. Data, numbers, sources, and References

### 9.1 Numbers — source + date in the same sentence

- **Every number carries its source + year (or full date) in the same sentence.** A label in the PREVIOUS paragraph does not satisfy this.
- **LoD sources are registrar price pages + registry/IANA records + price-comparison tables read on a stated date.** When LoD publishes a statistics article, that article becomes the first source.
- **Number discipline:** do not inflate numbers without need. Minimum 3 concrete numbers per article (§2.3 item 2).
- **Numbers named in an article link to the relevant statistics article when one exists** (§11).
- **Differences between sources are DISCLOSED, not hidden** — the difference itself can be a finding (e.g. renewal prices spread $79.98–$135.50 across registrars). A limit that affects the strongest claim must be named in the same paragraph as that claim (§3 item 7).
- **Never write a number / name / quote / price / link that is not verified.** The absence of a source is a legitimate answer — write it as an answer (in the FAQ), do not invent a substitute number.
- **Derived arithmetic is recalculated** from the source numbers; discarded numbers are recorded in the draft/package as working notes (not in the published article).

### 9.2 References — only for material from primary sources

- **References are only for material drawn from PRIMARY SOURCES** (owner decision 2 Dec ~00:02, carried from Bongda v1.2). Every claim that comes from a primary source MUST have a Reference entry.
- **Information already considered common knowledge does NOT need a Reference — and must not be forced.** If the general reader already knows or accepts the fact without needing proof, no source needs to be found for it. Quick test when in doubt: "does the reader need proof to believe this?" — if not, it is common knowledge.
- **LoD examples — References mandatory:** registrar prices per registrar (e.g. Porkbun .io renewal $51.80, October 2026); registry facts (e.g. Identity Digital runs .ai since January 2025; Internet Computer Bureau manages .io per IANA); wholesale price changes (e.g. .ai wholesale $70 → $80 on 5 March 2026); restoration fees per registrar (e.g. Namecheap $190, Dynadot $460); sovereignty/registry events (e.g. the October 2024 Chagos agreement, the May 2025 treaty).
- **LoD examples — common knowledge, no Reference needed:** "a domain name is the address of a website"; "you need a registrar to register a name"; "a renewal extends a registration".
- **Sources are cited ONLY through Reference links.** For material that is genuinely drawn from a primary source, the source is never named/promoted in the intro, body, or caption. Outside brands in the body are NOT named as proof of a success story — exception: the brand itself is the subject being reported, or a tool/case name that is genuinely part of the fact (e.g. a registrar's price as a fact, not a promotion).
- **Video is a full primary source** — not only the embedded ones: what is said in it (statements, opinions) AND what is seen and heard (atmosphere, scene details, actions, sounds, crowds) are sources. Other trustworthy videos (official channels, media, institutions, original recordings) may also be quoted even when not embedded. What is quoted must have been genuinely watched/listened to and recorded as it is, with attribution (video + minute where relevant); a video that is used enters References. Embed a video where relevant, with a short summary written from genuinely watching it.
- **LoD Reference format:** `- Source Name, "Title." raw URL` — source name, quoted title, then the raw URL as plain text (not anchor text). **LoD differs from Bongda:** Bongda (§9.2) forbids long raw URLs as visible text (they overflow on a 360px phone) and uses the source title as anchor text. LoD's verified packages use the raw URL as plain text — that is the LoD format, kept as-is. 0 orphan References — every Reference entry must be used/mentioned in the body; every primary-source claim must have its entry.
- **Statistics articles are FROZEN yearly editions:** an old edition is not rewritten, not re-dated, not re-numbered. A new year's edition = a SEPARATE NEW article (new title + new slug with its year, new publish date, a link to the old edition as "Read also" / reference). Before rewriting any article, first check whether it is a statistics article — if yes, do NOT rewrite it.

### 9.3 Statements from reputable real news or video

Where relevant to the topic, an article **MUST add a relevant statement from reputable real news or video** (owner decision 2 Dec ~00:04, carried from Bongda v1.3).

- **What "reputable" means for LoD:** an official announcement from a registry (e.g. Identity Digital, Internet Computer Bureau) or from IANA/ICANN; registrar announcements; news from media with a reputation in the domain field; an official video from a registry/registrar or a reputable channel in the field. What is quoted is its statement, not the writer's opinion — and the statement must be directly relevant to this article's topic.
- **Directly relevant, not a paste.** The statement must answer or strengthen one point in the article body — e.g. a wholesale price rise, a registry transfer, a policy change. A statement that is only "about domains in general" but has nothing to do with this article's question is a paste: do not use it.
- **Quoted accurately + with its date.** A quote must be word-for-word correct, or a paraphrase faithful to its meaning — do not twist it, do not cut it until its meaning changes. The statement's date is written in the same sentence (announcement/news/video date), as in the numbers rule §9.1.
- **Its source enters References.** A statement from reputable news/video is primary-source material — so its entry MUST be in References (§9.2). The source's name is not named/promoted in the intro, body, or caption; the source is only cited through the Reference link.
- **Video: only what has genuinely been watched.** A summary of a statement from a video is written from watching it directly (the video rule §9.2 still applies); embed the video where relevant, with a short summary from that watching. A video that has not been watched must not be quoted — its title or description is not proof of its content.
- **What has no reputation, no clear source, or is not relevant — do not use it, do not quote it.** Including: news from a site with no clear owner/editor, a video from an anonymous channel with no track record, a viral claim with no primary source, and an expired statement (e.g. an old rule already replaced by the registry).
- **LoD examples — worth quoting:** an Identity Digital announcement about a .ai wholesale change; an IANA record about a ccTLD manager; a registrar's published renewal-price change.
- **LoD examples — NOT worth quoting:** a random forum comment with no verifiable name; a "how to get rich with domains" video from an anonymous channel; news about another registrar with no connection to this article's topic.
- **If there is no relevant reputable statement, do not invent one and do not force one.** Write in the draft/package as a working note: "no relevant statement found" — and the article still publishes without one. That working note does NOT appear live (§12).

### 9.4 Domain risk — named, not hidden (LoD only)

Every LoD article names the domain-specific risks that apply to its topic, in the body — not only in the disclaimer:

| Risk | What it means for the reader | Where it must appear |
|---|---|---|
| Lapse / recovery cost | Letting a name lapse can cost $80–$200+ to recover; restore fees climb fast (Namecheap $190, Dynadot $460, per registrar) | Any buying/renewal article; "Before You Buy" checklist |
| Premium renewal | A premium name can renew at a premium price every year, not just once | Any article about premium or aftermarket names |
| Renewal above registration | Some registrars charge more to renew than to register the same name | Any price article; the price table + §10.6 rule 2 |
| Registry / sovereignty risk | A ccTLD's manager or sovereign can change (Chagos transfer: October 2024 agreement, May 2025 treaty); a registry can raise wholesale prices ($70 → $80, 5 March 2026) | Any ccTLD article; any article about long-term holding |
| Two-year minimum | .ai sells only in two-year blocks (registration, renewal, transfer); the first invoice is always two years | Any .ai article; any article comparing TLD costs |
| Transfer rules | A transfer adds years and can reset the renewal clock; a transfer can fail on a locked or recently-registered name | Any article about moving a domain |
| Trademark | A name can infringe a trademark even when it is available to register | Any expired-domain or brand-name article; §10.6 rule 4 |

A buying article that never mentions what can go wrong is incomplete (§3). The disclaimer line ("This article is general information, not legal advice.") does not replace naming the risks.

### 9.5 News standard — LoD (owner decision 4 Dec 2026)

- **News is a complete report from several sources — comprehensive and thorough.** A LoD news article is not a short blurb: it reports the story fully, drawing on several sources, and leaves the reader with the whole picture. One source alone is not a report.
- **Real images.** News carries real images — a real photo of the subject or a real screenshot — not an illustration, not a graphic. (The featured-image style §10.5 still governs the featured image.)
- **Statements from figures on social media may be embedded.** A relevant statement by a relevant figure, posted on social media, may be quoted and embedded in the news article — with the person's name, the platform, and the date. Only where it is directly relevant to the story; the quote must be accurate and complete enough not to change its meaning.
- **Video from official channels may be cited as a source, with the source named.** A video from an official channel (registry, registrar, IANA/ICANN, WIPO, or another official source) is a citable source for a news article; the channel/source is named, and the video is genuinely watched before it is cited (§9.3). An anonymous channel with no track record is not a source.
- **Publish dates are backdated — varied, never the same day as the statistics article.** News publish dates are moved back (PBN rule: varied, backdated 1–14 days from install day, no two articles on one site on the same day) so that no news article in a package shares its publish date with the statistics article it supports — and no two news articles share a date with each other.

---

## 10. Media standard — List of Domains

### 10.1 Supporting media — the three-tier system

- **LoD media use the THREE-TIER SYSTEM (owner decision 2 Dec ~00:14, carried from Bongda §10.1):** Tier 1 — a real screenshot, only where the image ITSELF is the proof; Tier 2 — an illustration labelled "Illustration — not a screenshot", from verified facts, where access is blocked or no usable screenshot exists; Tier 3 — no image, the steps written as a numbered table. Choose the tier per media item — do not force one tier for everything.
- **Illustrations (Tier 2):** realistic like the real thing, labelled **"Illustration — not a screenshot"** (English label — LoD is English; Bongda's label is the Indonesian "Ilustrasi — bukan tangkapan layar"), without naming the reference source.
- **Illustrations use the site's identity colours: navy + gold `#FFD400`** (LoD identity — gold price tags and gold scales on navy; **LoD differs from Bongda:** Bongda's identity is navy `#1C1534` + teal `#14B8A6`). Table headers use the same gold (`#FFD400` background, black text — see §14).
- **Illustration reference sources: from pictures/screenshots in INTERNET ARTICLES on the same topic** — not from archive material. Method: take a picture/screenshot from an internet article on the same topic as reference → redraw it as a realistic illustration (layout, columns, buttons, wording following the real screen) → label it clearly. Guards: the illustration is redrawn from the reference (not copying their image file); its contents must match verified facts, text/numbers are not invented; the source article's claims are not copied verbatim.
- **Screenshot bank per flow:** screenshots for recurring flows (WHOIS lookup, registrar name search, DNS settings, domain-age check) are captured once and reused in every article that needs them.
- **If no media is usable at any tier, leave the slot empty — do not substitute AI or a poster.** Media already in an old article is counted per role (do not delete old media without confirmation); the media package is scaled to the article's length and complexity.
- **Media count as part of "more complete than anything that has ever existed"** — an article without adequate visual proof is not yet complete.
- **Baseline per article (LoD practice, from the verified packages):** featured (1200×675) + INF1 (900×1200) + INF2 (900×1200). INF1 sits after "In Short"; INF2 sits after the section the package names. For step-by-step guides, at least one infographic must support a NON-step section (e.g. costs, risks, comparison) — not a duplicate of a step screenshot (see §10.6).

### 10.1a Screenshots per step (step-by-step guides)

- **Every numbered step has its own screenshot (owner decision 2 Dec ~01:11–01:13, carried verbatim in spirit from Bongda v1.12 §10.1a):** one screenshot for each different screen the steps use, placed at the step that first uses that screen. If several steps use the same screen, that screenshot is enough once — do not repeat the same screen just for the count.
- **A screenshot is a REAL screenshot from the internet, edited — NOT a mockup, NOT a screenshot of our own account.** Take a real screenshot of the relevant screen, then edit its contents before use.
- **English example values (LoD is English, and the values fit the domains niche literally):** domains inside a screenshot use `example.com` (URL `https://www.example.com`), emails use `you@example.com` — NOT a company's real domain/email, not someone else's, no invented addresses. Another person's token or data inside a screenshot is replaced with a clearly-example token. **Never use a real customer's domain, a real person's email, or a real account's data in a screenshot or an example.**
- **Alt "Screenshot:" + descriptive caption, without naming the source.** Every screenshot's alt starts with "Screenshot:", its caption explains what the screenshot shows in relation to that step. The screenshot's source is not named in the article.
- **Verify before use:** every screenshot is checked in full + 3 crops (cuts) before being shown to the owner or installed — text readable, no other person's real data left, example values correct.
- **Technical format follows §10.5:** WebP, <102,400 B, AI traces 0 (stripper + independent byte scan).
- **If a screenshot for a step cannot be found or cannot be edited cleanly, record it as a gap in the package (not a reason to delay publishing) — the slot follows later, not replaced with an illustration.**

### 10.2 Data Explorer motion for LoD statistics articles (when they exist)

This rule applies to LoD statistics articles when LoD publishes them:

- **A statistics article's infographic is built as an HTML "Data Explorer" motion — NOT a static image:** one motion box holding 3 key numbers (animated counters), a year slider button where 2 comparable years of data exist, comparison bars, branding + a MANDATORY credit line linking to the article itself, WITHOUT an external source line (sources are already in References). Text is real HTML text (reflows on a phone, not text inside an image). Responsive (container 100%, max 720px; stacks at ≤560px; tested on a 360px phone). One self-contained file with no external dependencies. Text colour MUST be explicit in the CSS of every element.
- **Exception:** a static image only where the visual cannot be built in HTML (a map, a real interface screenshot, a photo) — its text must still be readable on a 360px phone.

### 10.3 Review rule (when LoD publishes a registrar/tool review)

- **Do not write an article as if a registrar or tool has been tested when in fact only its documentation was collected.** Distinguish a documentation-based review from a hands-on tested review. If product access is not available, do not invent test numbers/results — explain the limitation and mark the parts that need testing.

### 10.4 Choosing the infographic type from the message type

The message first, then the form. One infographic, one message (two messages = split into two images). The same type for the same message. The simplest form that is enough. Text readable on a phone without zoom. Numbers only from verified sources, and the source is written on the graphic.

| Message type | Infographic type |
|---|---|
| Portion (part of 100%) | Donut |
| Comparison | Bars |
| Change over time | Line |
| Shrinking process | Funnel |
| Sequence | Timeline |
| Decision | Decision tree |
| Rules | Cards |
| Summary | Poster |
| Flow | Flowchart |
| Parts of a thing/concept | Labelled explainer diagram |
| Two things side by side | Side-by-side cards |
| Visual sequence with photos | Photo storyboard |
| Location | Map |
| Hierarchy | Pyramid / tiered tree |
| Numbers, trends, rankings | Data Explorer motion |

**Bans:** a donut only when its slices make 100% (max 5–6 slices, the rest "Other"); a line only for a time series; 3D shapes are banned; no decoration that explains nothing.
**Varied formats:** do not use one format for every article — vary the format by message type (donut, bars, line, funnel, timeline, decision tree, cards, poster, flowchart, map, pyramid, photo sheet) and the medium (static image, embedded HTML, Data Explorer motion).
**Build templates** stay in three forms: embedded HTML, photo sheet, static image; LoD accent colours: navy/gold.

### 10.5 Technical media rules (apply to LoD)

- **All new media WebP, <102,400 B.** Featured 1200×675 + infographics 900×1200 per article.
- **Featured image style (owner decision 4 Dec 2026):** the featured image is a **cinematic, ultra-realistic image with micro detail, relevant to the topic** — a photographic scene, not a flat illustration or a graphic. It must show the article's subject as it really looks (a real screen, a real object, a real place), composed cinematically. Flat vector-style featured images do not meet this standard.
- **Featured placement (LoD/Blogger practice):** the featured image is placed as the FIRST image in the body, with its caption as a plain-text paragraph directly below it. **LoD differs from Bongda:** Bongda (§10.5) sets the featured image in the WordPress featured-image panel and does NOT paste it in the body. LoD (Blogger) places it first in the body. Infographics are inserted as Image blocks after the heading the package names.
- **All new media MUST be clean of AI traces BEFORE use** (owner rule 26 Nov 2026): stripper `~/workspace/rnd/metadata-strip/bersihkan-metadata.py` — drop WebP chunks `EXIF` + `XMP ` + `C2PA` (+ defensive `JUMD`/`JUMBF`); the correct VP8X flags are EXIF=0x08, XMP=0x04. **Verification MUST be an independent byte scan (`sisa_jejak()`)** — the script's own "OK" report is NOT enough (it has happened: the old script claimed OK while an 18,864-byte C2PA chunk was still intact).
- **Batch of 827 raw files POSTPONED** on the owner's order ("Later, remind me again") — do NOT run it until the owner approves again.
- **Captions:** max 2 content sentences, max 25 words per sentence. **A source/credit line in a caption is a LABEL, not a sentence** (QC decision 25 Nov): it does not count toward the 2-sentence caption limit, and its words do not count toward the 25-word limit. Package verification must record it as "2 content sentences + 1 source line"; if folding the source into the sentence still stays ≤25 words, fold it. The `<p>` caption opening counter MUST exclude `<p>` table captions matching `Tabel \d+[.:]` — BOTH punctuation forms (dot and colon).
- **LoD table-on-phone rule (§14):** tables scroll horizontally inside their container AND the header stays gold; verify at 360px.
- **Media are produced PARALLEL + BATCH + USE WHAT EXISTS:** media are made in parallel with draft writing for every article in a wave (featured + infographics made at once, one final check) + use what exists (downloaded sources, finished proof — do not remake them). **Data checking stays MANDATORY — it is not cut** (skipping it makes the article fail the gate and the fix takes longer). Media are made RIGHT AWAY, in parallel with draft writing — not waiting for the gate to pass. What still waits for the gate: the install package and the installation.
- **Do not delete old media without confirmation** (old motion files stay in the Media Library; old featured backups are not deleted).

### 10.6 Supporting media — the seven LoD value-adds (owner decision 2 Dec ~02:10)

Each rule below is one supporting-media idea the owner ordered into this standard. One rule per idea: when to use it, what it must contain, what is forbidden. These sit alongside the baseline (featured + INF1 + INF2, §10.1) — they are not replacements for it.

**1. Domain-tool screenshots — WHOIS results, registrar name search, DNS settings, domain-age checks.**
- *When:* any step-by-step guide or explainer that walks through a tool (a WHOIS lookup, a registrar name search, DNS settings, a domain-age check). This is the Tier 1 form of §10.1a.
- *Must contain:* the real tool screen, edited; `example.com` as the queried domain, `you@example.com` as any email shown; alt starting "Screenshot:"; a descriptive caption naming the step it proves; no source named.
- *Forbidden:* mockups; screenshots of our own account (with real domains, emails, or tokens); any real domain or email belonging to anyone; an unedited screenshot that leaks another person's data.

**2. Registrar price bar charts — renewal-price comparison bars.**
- *When:* standard in every price article (any article whose question is "how much does X cost"). The .ai article's renewal chart is the model.
- *Must contain:* horizontal bars per registrar; first-year and renewal figures as separate values; the check date on the chart; the source named on the chart (e.g. DomainTyper, 27 November 2026); numbers verified against the price table in the same article.
- *Forbidden:* bars without numbers; first-year and renewal prices mixed into one bar; undated prices; prices from a single registrar presented as "the market".

**3. Domain lifecycle diagram — one timeline infographic.**
- *When:* any article about expiry, renewal, redemption, or drop-catching; at least once in the expired-domains cluster.
- *Must contain:* one timeline — registration → renewal → expiry → redemption → release → drop-catch — with the length of each stage labelled where the registry publishes it (e.g. the redemption window in days) and the source named.
- *Forbidden:* inventing stage lengths; presenting one registry's windows as universal; a lifecycle without the drop-catch end.

**4. Expired-domain decision tree — yes/no branches to a buy / skip decision.**
- *When:* any article that recommends buying (or skipping) an expired domain.
- *Must contain:* yes/no branches in this order — spam check → backlinks → trademark → history → decision (buy / skip); each branch end states the decision plainly.
- *Forbidden:* a tree that always ends in "buy"; branches without a check the reader can actually run; trademark advice beyond general information (the disclaimer line covers it, §7.3).

**5. TLD origin map — a small map for country-code TLDs.**
- *When:* any country-code TLD article (e.g. .io, .ai, .co, .ly).
- *Must contain:* a small map showing where the territory is, the territory name + country/region, and the registry/manager where verified.
- *Forbidden:* a map without labels; presenting a ccTLD's territory as the market it serves (e.g. implying .io is "British" in the market sense); maps with invented borders.

**6. Pre-purchase checklist card — five quick checks at a glance.**
- *When:* any buying guide (buying, selling, or choosing a domain). This is the card form of the "Before You Buy" / "Before You Register" close (§3 item 6).
- *Must contain:* exactly five quick checks, each one line, readable at a glance, each checkable by the reader before paying.
- *Forbidden:* more than five checks; checks that need data the reader cannot get; a checklist that repeats the article's headings instead of checks.

**7. "Check it yourself" box + price-check date stamp — links to the real tools.**
- *When:* every article that quotes prices (and every price table).
- *Must contain:* links to the actual tools the reader can use to verify the numbers (a WHOIS lookup, registrar price pages, price-comparison pages); every price table carries its check date in the article (e.g. "Checked 27 November 2026") and the same date on the chart (§10.6 rule 2).
- *Forbidden:* links to tools that were not actually used to check the numbers; a check date that is not the real check date; "check it yourself" links that lead to a signup wall with no free lookup.
- *Note:* the "Check it yourself" links are the article's own verification tools — they are NOT Reference entries unless the tool's data is cited as a source (§9.2).

---

## 11. Internal links — mandatory, contextual, never forced

- **Internal links are MANDATORY in every article** for SEO — only to relevant content, as **contextual anchors where the reader genuinely wants to know more** (not a link list at the end, not a forced link).
- **Pillar ↔ cluster ↔ sub-cluster.** Cluster articles link to the pillar and to their sibling sub-clusters where relevant; sub-clusters link to their parent cluster and to the pillar. The anchor is the destination title verbatim, or a natural phrase the package §3 names.
- **LoD differs from Bongda on automation:** Bongda (§11) uses Internal Link Juicer trigger phrases on WordPress. LoD is on **Blogger — there is no ILJ**. All LoD internal links are written manually and contextually. Do not claim an automatic link exists in LoD.
- **Numbers named in an article link to the relevant statistics article when one exists.**
- **Internal links must NEVER point to a 404.** A link to an article that has not yet published stays PLAIN TEXT in the body, with a follow-up note in the package §3 ("link this phrase after the target publishes — no re-gate"). The phrase is linked in a later no-re-gate edit once the target is live (precedent: the OFM Pack follow-up, 1 Dec 2026). A link to a not-yet-live article may only exist in the draft/package with a "target not yet live" note — and must be live no later than when the last article of that wave publishes.
- **External links:** only to relevant, verified sources; outbound links in References use the LoD format (§9.2). Do not link to our own sites from a cluster article except through the pillar/cluster map above.
- **"Read also:" / "Read:" blocks** — one manual link to a relevant article, placed after the section it belongs to. Navigation pointer sentences ("Read also:" / "See also:" / "Learn more:" / "Read:") are EXCLUDED from the prose count (§6.1).

---

## 12. Things banned from live

1. **TO-VERIFY / TO-DECIDE / TO-CONFIRM lists in live — FORBIDDEN.** Internal draft notes are working notes, not article content. **Owner decision 2 Dec ~00:12 (carried from Bongda): delete them — a TO-VERIFY list is always deleted before install and never appears live.** A fact that is not yet verified must be verified first, or its claim deleted — never installed with a "not yet verified" note.
2. **Draft markers** (`[TO-DECIDE]`, `[TO-VERIFY]`, `[TO-CONFIRM]`, placeholder email/name/legal entity) — 0 in live.
3. **A body that starts with `<!-- wp:post-content -->` — FORBIDDEN.** That opening tag swallows the whole body on render (the body shows empty in REST and on the front end). Post-save verification MUST read the fresh feed (content length + intro) — "Post updated." + the editor's word count do NOT prove the body renders.
4. **A word-count jump after saving, accepted as an "artifact" without verification — FORBIDDEN.** Every jump that does not match the requested edit MUST be verified from the fresh feed before it is accepted.
5. **DO NOT ANNOUNCE INTERNAL PROBLEMS TO THE AUDIENCE.** If something is missing in an article or on the site, just complete it — do not announce the internal problem, do not frame the work as better than a previous writer's, and do not share a link before the page is genuinely live. For LoD: share a link only once the page is genuinely live (after publishing + passing the live gate). Never share a URL as "done" when only a supporting entry was changed and the target article is still the old version.
6. **A sentence disclosing AI help — FORBIDDEN anywhere** (§7.1 item 9).
7. **A `<p>Main image: AI illustration.</p>` paragraph — FORBIDDEN** (§7.1 item 10).
8. **"Hello world!" and WordPress sample content** — must not appear on the live site (not applicable to Blogger, kept here so a migrated draft never brings it in).

---

## 13. Similarity between drafts, verification, and workflow — NO-PRE-GATE PILOT (v1.1)

### 13.1 Similarity between drafts — difflib sweep, not just shingles

- **Sentences must not be similar across drafts.** LoD MUST run the **difflib sweep of the canonical checker** (`checker-kanonik.py` with the full comparison set) as part of verification — NOT only the 8-word shingle (`banding-8kata.py`). Shingles are blind to one-word variants: one word changed in the middle splits the run, so an 11-of-12-words-identical sentence passes as a "6-word run under the threshold". Difflib thresholds: **≥0.80, or ≥0.70+LCR≥6**.
- **The checker shows only the top 20 pairs** — pairs 21 and below are hidden. A post-marker sweep MUST be re-tested on the recipe-applied copy (checker + counter + paragraphs); "20 pairs" from one run is not proof there is no 21st pair.
- **Fix recipes must NOT be reused across drafts.** Each recipe must be tested against the full set, not one comparator, and must not copy another draft's recipe wording.
- **Adjudicated non-finding classes** (do not "fix" them for the numbers): home-care templates; the home closing frame; address/WA boilerplate; the service frame; the verbatim disclaimer line (§7.3).
- **A difflib sweep number ≠ a checker number** — two methods, two numbers, both correct in their method (raw including cross-file duplicates vs deduplicated). Quote ONLY a number you verified yourself from the tool output you read, AND name its method. Never pass on a coordinator's sweep number without checking.
- **A "clean" claim MUST carry the note that the checker has a prefilter** (the checker skips pairs where one side is a statistics sentence and pairs with LCR < 8; also "OPENING NOT DETECTED" when a draft opens with an H2). If QC finds a pair the checker skipped, that is not a QC error — fix it with a tested recipe.
- **The binding QC LCR method KEEPS punctuation and is case-sensitive** (if the 6th word of the shared run differs only by a sentence-end dot, QC-LCR = 5, not 6).

### 13.2 Mandatory tools and flow (LoD — NO-PRE-GATE PILOT, v1.1)

1. **Canonical checker** `~/workspace/rnd/checker-kanonik/checker-kanonik.py` = mandatory pre-gate for every draft. Rejects a draft without a comparison set. COMMA-attachment caveat: §6.1.
2. **Package verifier** `~/workspace/rnd/package-verifier/verifikasi-paket.py` = the pre-install gate for every package (use `--media-dir` so media md5s are checked too). The assertion reads the VERDICT line (`TIDAK LOLOS` absent + `LOLOS` present) — `'LOLOS' in out` also passes when the verdict is `TIDAK LOLOS`. The verifier MUST be run on the written package file; the verifier does NOT check §3 figcaptions — count §3 caption words by hand (§10.5).
3. **Media brief generator** `~/workspace/rnd/media-brief/buat-brief-media.py` when a draft enters the gate.
4. **Write TERBIT.md after the installation finishes**, for every install package.
5. **Post-install verification from the fresh feed** (not from the editor): title, slug, publish date, label, Search Description = meta (or faithful cut), H2/table/References vs Guard, media byte-identical (md5), internal links live. **Verify md5s from the files on disk in the same turn — never quote md5s from memory/notes.**
6. **No-pre-gate pilot (binding, 2 Dec ~02:17):** draft gate → live gate → light re-gate no longer hold back publishing. Articles publish directly; QC checks published articles afterwards and issues a prioritised fix list. The tools in items 1–3 above remain the room's pre-publish self-checks.
7. **The writer NEVER certifies their own draft** (§6.2). Verification is held by the checker team; R&D trains and improves the system.

---

## 14. Table standard — List of Domains

### 14.1 Writing/package rules (how a table is written in §4)

- **Every LoD table is written as a markdown table in §4** between `[TABLE 1]` … `[/TABLE 1]` markers, and converted at install into **ONE HTML table inside `<div style="overflow-x: auto;">` + `<table style="white-space: nowrap; min-width: 620px;">`**. Delete both marker lines. Do not change the table's contents (data rows verbatim from the draft).
- **A table's contents must NOT be cut / split in the middle of a word or a number.** Numbers like "$51.80" and words like "Spaceship" must stay whole — never split into "$51. / 80" or "Space / ship".
- **Every price table carries its check date** in the article, directly under the table ("Prices are DomainTyper's six-registrar table, checked 27 November 2026. Three years means the first year plus two renewals, before taxes and fees.") — see §10.6 rule 7.
- **Count the tables in the live HTML and make sure the count matches** before the install is declared finished.

### 14.2 LoD table identity — navy + gold

- **LoD table headers use the LoD identity (navy/gold).** The `.postBody` style block at the END of the body sets it: header background `#FFD400`, black text, bold, padding 10px 14px, left-aligned; even rows `#F7F7F7`. The style block stays at the very END of the body — never move it to the start.
- **The style block is part of §4, not of §4.1.** The installer pastes it verbatim at the end of the body; §4.1 (package metadata below the style block) is NEVER pasted.

### 14.3 Mobile check

- **Verify live at 360px:** fetch the live page with an Android mobile user-agent and inspect its HTML yourself — the desktop view + editor preview can hide defects that only exist on a phone. Make sure each table scrolls inside its container, no word is broken in the middle, and the page does not shift sideways at 360px.
- If a very wide table is still hard to read on a phone, replace it with a shorter summary table + a link to the full data.

---

## 15. Model example — ".ai Domain Cost: 5 Proven Ways to Pay Less"

The most complete LoD article in the verified-package form. Used as an example of the finished form — not just rules. (Form model from the verified install package, guard-verified 29 Nov 2026; install in progress 2 Dec 2026.)

- **Title:** ".ai Domain Cost: 5 Proven Ways to Pay Less" — **42 characters.** 4 title elements: number **5** (= 5 facts in the content) + power word **Proven** + keyword verbatim **".ai Domain Cost"** + promise **"to Pay Less"**.
- **Focus keyword:** `.ai domain cost`. Slug = `ai-domain-cost`. Meta 159 characters, carries the keyword verbatim. Search Description 130 characters, faithful cut of the meta.
- **Opening:** 3 first-person paragraphs — a checkout scene, the correction ("That doubling is not a trick and not a mistake."), the writer's standing ("I have priced .ai names at half a dozen registrars before recommending one.").
- **"In Short":** 5 bullets, each one key fact.
- **Body:** 5 numbered fact sections (H2 = 10 total, H3 = 5 FAQ questions); a 6-row registrar price table (GoDaddy, Spaceship, Crazy Domains, Nominus, Marcaria, Netim) with the check date under it ("checked 27 November 2026"); "Before You Buy" checklist of 5 checks; the verbatim disclaimer line; Methodology (2 paragraphs, sources + read dates); References 7 (primary sources + 2 internal LoD links).
- **Media:** featured 1200×675 (gold $160 price tag + two-year calendar on navy) + INF1 (renewal bars by registrar) + INF2 (five numbered fact cards); captions 2 sentences each; alt texts unique per image, keyword in the featured alt.
- **Risk named in the body:** two-year minimum, renewal above registration, restore fees ($190 / $460), wholesale rise.
- **How to use this example:** when in doubt whether a rule is met, compare the new draft with this article — its title, its opening, its In Short, its table, its FAQ, and how its images are captioned. If the new draft is not as complete, it is not finished (§8).

---

## 16. Pre-publish checklist — a checking tool (not just read)

How to use: run each item **with the tool written next to it**. An item with a tool = run the tool and record its output. A "manual check" item = judged by a human in the way written — do not guess, do not skip. A draft is declared ready to publish when EVERY item is ticked (or its exception is reported in writing). The writer NEVER certifies their own draft — an independent checker runs the tools.

### 16.1 Title, keyword, meta, Search Description

- [ ] **Title carries a NUMBER** — How to check: count the content items (numbered steps/facts/options) by hand, match them to the title number. Tool: `python3 -c "print(len('TITLE'))"` for length + manual item count.
- [ ] **Title carries a POWER WORD** — How to check: match it against the §5.2 working list (manual check). A title without a power word = fail.
- [ ] **Title carries the FOCUS KEYWORD verbatim** — How to check: `grep -i "keyword" draft.md` (lowercase, exact phrase) on the title line. Tool: grep.
- [ ] **Title carries a PROMISE** — How to check: manual check — the §5.3 promise is in the title AND proven by the article's content.
- [ ] **Title ≤60 characters** — How to check: `python3 -c "print(len('TITLE'))"`. Tool: Python.
- [ ] **Slug = focus keyword** — How to check: compare the draft header slug with the keyword in slug form (lowercase, spaces → `-`, leading dot dropped for TLD keywords). Tool: grep + read the header.
- [ ] **Meta 140–160 characters, 1–2 sentences, carries the keyword verbatim** — How to check: `python3 -c "print(len('META'))"` + grep the keyword in the meta. Tool: Python + grep.
- [ ] **Search Description = meta verbatim (or the faithful cut)** — How to check: compare the package's Search Description with the meta, character for character. Tool: diff/grep. After install: check the Search Description from the fresh feed (not from the editor).
- [ ] **Keyword exactly 1× in the opening** — How to check: canonical checker (OPENING KEYWORD group) + manual count of the 3 first prose paragraphs before the first H2. Tool: canonical checker.
- [ ] **Keyword in image alts** — How to check: read the featured alt + infographic alts in the package §2. Tool: grep the package (`grep -i "alt" package-*.md`).

### 16.2 Paragraphs, sentences, openings

- [ ] **Paragraph checker 0 violations** — How to check: `python3 ~/workspace/cek-aturan-paragraf.py <draft.md>` — max 2 sentences/paragraph, max 25 words/sentence, merge rule. Tool: paragraph checker.
- [ ] **Openings max 2× prose / 3× list** — How to check: **manual check** — count the first word of every new prose sentence (opening + Methodology + FAQ answers) by hand; recount after every wording change. The checker does NOT check this.
- [ ] **One sentence never split across two paragraph blocks** — How to check: manual check while reading the draft — one sentence = one block, not cut across blocks.
- [ ] **No `<br>` between sentences inside one paragraph** — How to check: `grep -n "<br" draft.md` must be 0 in the body prose. Tool: grep.
- [ ] **No "Contents" section in the body** — How to check: `grep -ni "contents" draft.md` (in the body) must be 0. Tool: grep.

### 16.3 Human writing / anti-AI

- [ ] **11 human-writing tests pass** — How to check: **manual check** (§7.2) — a reader who is NOT the draft's writer answers all 11 tests and records the answers per article. A checker result of 0 violations is a necessary condition, not an audit pass.
- [ ] **0 definitional openings / patterned openings / template closings / cliché phrases / meta labels** — How to check: **manual check** + grep the banned phrases (`grep -ni "in the digital era\|it is important to note\|In conclusion\|The position of this article" draft.md`). Tool: grep + manual reading.
- [ ] **0 sentences disclosing AI help** — How to check: `grep -ni "AI\|artificial intelligence" draft.md` in the body (0 relevant — "Main image: AI illustration." is also 0). Tool: grep.
- [ ] **0 paragraphs `<p>Main image: AI illustration.</p>`** — How to check: `grep -n "Main image: AI illustration" package-*.md` — only the checklist ban line may appear, never in the body. Tool: grep.
- [ ] **1 firm position + 1 writer's choice + honesty about limits** — How to check: **manual check** — point at the sentences (§7.2 tests 8–9, §7.3).

### 16.4 Comprehensive and research

- [ ] **SERP/PAA/forum question list written + counted as answered** — How to check: **manual check** — the question list (SERP top 10 + PAA + forums + registrar help pages) is recorded, each question marked answered fully / partly / not yet; count X/Y. Tool: the question list in the brief/research.
- [ ] **Audit vs 3–5 best articles** — How to check: **manual check** — every competitor subtopic exists + the additions they missed are recorded.
- [ ] **Every number sourced + dated in the same sentence** — How to check: **manual check** while reading the draft + grep for unsourced numbers when in doubt. No invented numbers.
- [ ] **Differences between sources disclosed; the strongest claim's limit in the body** — How to check: **manual check** (§3 item 7, §9.1).
- [ ] **Domain risks named where they apply** — How to check: **manual check** (§9.4) — lapse cost, premium renewal, registry/sovereignty risk, two-year minimum, transfer rules, trademark: each risk that applies to the topic is named in the body.
- [ ] **References 0 orphans; only for primary-source material; LoD format (name, "Title.", raw URL)** — How to check: compare the Reference entries with the primary-source claims in the body; common knowledge needs no entry (§9.2). Tool: grep + manual reading.
- [ ] **A statement from reputable real news/video added where relevant; where none exists, "no relevant statement found" is recorded in the draft/package** — How to check: **manual check** (§9.3) — the statement is directly relevant to the topic, quoted accurately + dated, its source is in References, the video was genuinely watched; news/video without reputation or relevance = 0 in the body. Where nothing relevant exists, the working note in the draft/package exists and the body invents no statement.
- [ ] **Statistics articles (where they exist): frozen editions, a new edition = a new article** — How to check: **manual check** (§9.2).

### 16.5 Media, infographics, tables

- [ ] **Infographic type = message type** — How to check: **manual check** with the §10.4 table (donut/bars/line/funnel/timeline/decision tree/cards/poster/etc.). One infographic, one message.
- [ ] **Media WebP, <102,400 B, featured + infographics per article** — How to check: `ls -l media/` + `md5sum media/*`. Tool: ls/md5sum.
- [ ] **Media clean of AI traces** — How to check: stripper `python3 ~/workspace/rnd/metadata-strip/bersihkan-metadata.py` + **independent byte scan `sisa_jejak()` = `[]`** (the script's own "OK" report is NOT enough). Tool: stripper + independent scanner.
- [ ] **Illustrations labelled "Illustration — not a screenshot", navy/gold colours, reference sources from internet articles on the same topic** — How to check: **manual check** (§10.1).
- [ ] **Step-by-step guides: one screenshot per different screen, at the step that first uses it; example.com / you@example.com; alt "Screenshot:"; full image + 3 crops verified** — How to check: **manual check** (§10.1a) — count the screens against the steps; read the example values in each screenshot.
- [ ] **Supporting media (§10.6) present where its rule applies** — How to check: **manual check** — price article → bar chart; expiry article → lifecycle diagram; buy/skip article → decision tree; ccTLD article → origin map; buying guide → checklist card; every price article → "Check it yourself" box + date stamp.
- [ ] **Captions max 2 content sentences, max 25 words/sentence; source line = LABEL** — How to check: count the caption sentences/words in the package §3 by hand (the verifier does NOT check §3 figcaptions). Tool: manual count.
- [ ] **Tables in the scrollable container; gold header; scrollable at 360px; numbers/words whole** — How to check: `grep -c "overflow-x: auto" §4` = table count; verify live at 360px (§14.3). Tool: grep + live 360px check.
- [ ] **Media made parallel + batch; use what exists where usable** — How to check: **manual check** (§10.5). Data checking is not cut.

### 16.6 Links, sweeps, packages

- [ ] **Internal links contextual and relevant; no links to 404** — How to check: read/click the internal links from the live page/draft; a not-yet-live target is recorded. Tool: manual reading + live check.
- [ ] **Difflib sweep with the canonical checker (full comparison set) — not just shingles** — How to check: `python3 ~/workspace/rnd/checker-kanonik/checker-kanonik.py <draft> --set <comparison-set>`; name the method (deduplicated) when quoting a number. Tool: canonical checker.
- [ ] **Fix recipes not reused across drafts** — How to check: **manual check** — compare the recipe with other drafts' recipes (§13.1).
- [ ] **Package verifier PASSES (verdict line)** — How to check: `python3 ~/workspace/rnd/package-verifier/verifikasi-paket.py --media-dir <media> --draf <draft> <package>` — the verdict is read from the VERDICT line, not a substring. Tool: package verifier.
- [ ] **Package §4 = draft word for word; does not start with `<!-- wp:post-content -->`; TERBIT.md written after install** — How to check: diff §4 vs draft + grep `wp:post-content` (0 at the start of §4). Tool: diff + grep.
- [ ] **Live verification from the fresh feed** — How to check: read the fresh feed (title, slug, publish date, label, Search Description = meta or faithful cut, H2/table/References vs Guard, media md5). Tool: feed + md5sum from disk in the same turn.

---

## 17. Needs the owner's decision — not yet decided

1. **Retrofit of already-live LoD step-by-step guides:** several LoD guides published before this standard have no per-step screenshots (§10.1a). **DECIDED by the owner 2 Dec 2026 ~02:14: RETROFIT the live guides** — the rule applies to already-published guides too, not only to new ones. Retrofit inventory (from the live feed, 2 Dec ~02:14; 41 articles live): 8 clear step-by-step guides — "How to Rank a New Website Fast: 5 Proven Steps to Page One", "How to Recover an Expired Domain: 5 Easy Steps to Save It", "What Happens When a Domain Expires: 5 Easy Steps to Save It", "How to Build a PBN: 7 Proven Steps to Rank Safer", "How to Redirect an Aged Domain: 4 Steps to Protect Rankings", "How to Point a Domain to Your Web Host: 7 Steps", "How to Do a WHOIS Lookup: 5 Steps to Read Any Record", "How Escrow Works for Domain Sales: A Step-by-Step Walkthrough". Borderline (numbered checks/ways, not "Steps" — body check needed before deciding): "How to Value a Brandable Domain" (5 Checks), "How to Check Domain Age" (5 Ways), "How to Choose a Domain Name for Your Business" (5 Checks); plus "How to Buy a Domain Name That Is Already Taken", "How to Sell a Domain on Afternic and Sedo", "How to Transfer a Domain to Another Registrar Without Downtime" (process articles — check bodies for numbered steps). Each retrofit = screenshots per distinct screen (§10.1a, verified full + 3 crops) + install into the live post; under the no-pre-gate pilot (2 Dec ~02:17) the install goes live directly and QC audits afterwards (no light re-gate before install).
2. **The three LoD parent drafts' gates are pending QC** ("Risks of Buying Expired Domains", "Aged Domain Backlinks", "How to Value an Aged Domain" — verdicts not sent as of 2 Dec ~00:58). This is a queue state, not a standard question — recorded here so nobody writes around it by changing the standard.
3. **Recorded contradictions in this file (v1.1, 2 Dec ~02:2x — the file governs, these notes do not change the binding rules):** (a) §18 still says "The Bongda no-gate QC pilot is NOT adopted" — stale v1.0 text left over from the v1.1 update; it contradicts §0, §13.2 item 6, and §19 (v1.1 entry + adaptation 11), which adopt the no-pre-gate pilot for LoD. The binding rule is v1.1: articles publish directly, QC audits afterwards. Do not use the §18 sentence to hold back publishing. (b) Item 2 above is out of date: the three parent draft gates were WITHDRAWN from the QC queue by owner decision 2 Dec ~02:17 (QC confirmed ~02:2x — 8 LoD rows removed from Menunggu, Menunggu now 11 rows); the three checker reports (each TIDAK LOLOS 1) stay on disk as post-publish audit input only, not as gates.

---

## 18. Adoption of the rules

These rules are set by the owner for list-of-domains.org on 2 December 2026, adopting the Bongda Article Standard v1.12 as the base with the niche adaptations recorded in this file. Rules change only through this file — every change is recorded in §19 with the date and what changed. The Bongda no-gate QC pilot is NOT adopted (§0, §13.2 item 6).

---

## 19. Changelog — versions and house rules

- **Version: v1.4 — 5 December 2026.** Comprehensive Article Standard adopted (owner decision 4 Dec ~23:02): LoD writing also follows `~/workspace/your_files/standar-artikel-komprehensif.md` (15 sections; Google Drive, anyone with the link can read) — QC standard as a checklist from writing (not a gate, consistent with the no-pre-gate pilot); real photos expected, several per article where possible, empty slot where no photo of the subject exists. Resolved conflicts (applied in the buying-pillar execution, 4–5 Dec 2026): the cinematic featured image (§10.5) stays; real photos go in the body; Reference URLs are now linkified (see adaptation 6); example values stay `example.com` / `you@example.com`; In Short stays at the start (§4.3); the owner's bombastic direction governs the title power word over the §5.2 working list.
- **Version: v1.3 — 4 December 2026.** News standard set by the owner: news is a complete multi-source report; real images; relevant statements from figures on social media may be embedded; video from official channels may be cited with the source named; publish dates backdated and varied, never the same day as the supported statistics article (§9.5).
- **Version: v1.2 — 4 December 2026.** Featured image style set by the owner ("gambar utama gambar sinematik, ultra realistis micro detail yang relevan dengan topik"): featured images are cinematic, ultra-realistic, micro-detail photographs relevant to the topic — not flat illustrations (§10.5). Note: the two gap articles published 4 Dec (buy 439, timeline 447) still carry flat-illustration featured images made before this rule; remaking them is a separate decision.
- **Version: v1.1 — 2 December 2026.** No-pre-gate pilot extended to LoD (owner decision 2 Dec ~02:17, "Sama seperti Bongda"): the v1.0 gate-first rule is suspended for the pilot (1 month, evaluation ~1 Jan 2027) — articles publish directly, QC audits after publishing (§0, §13.2 item 6, §17 retrofit rule, adaptation 11). 8 LoD items pulled from the QC queue the same night (5 live gates + 3 parent draft gates); 6 unpublished drafts to publish directly.
- **Version: v1.0 — 2 December 2026.** First version. Adopted from the Bongda Article Standard v1.12 (`~/workspace/your_files/standar-penulisan-bongda.md`, read in full 2 Dec 2026) on the owner's orders 2 Dec ~01:29–02:10 ("adopsi standar Bongda" + "ada ciri khas dan penyesuaian dengan Niche" + "Kita buat MD sendiri.." + the 7 supporting-media ideas, 2 Dec ~02:10).
- **Adaptations vs the Bongda base (the LoD character):**
  1. **Voice:** first-person practitioner ("I") is USED — Bongda forbids it (§2.1).
  2. **Structure:** "In Short" 5-bullet summary replaces Bongda's 3-element Summary prose (§3); "Before You Buy / Before You Register" checklist close replaces Bongda's "Before You Decide"; **Methodology is KEPT** — Bongda v1.2 deleted it (§3).
  3. **Disclaimer:** one verbatim line — "This article is general information, not legal advice." — replaces Bongda's three verbatim gambling-disclaimer sentences (§7.3).
  4. **Visual identity:** navy + **gold `#FFD400`** replaces Bongda's navy + teal `#14B8A6`; table headers gold on black (§10.1, §14).
  5. **Platform:** Blogger, not WordPress — Search Description (max 150, faithful cut when meta is 151–160) replaces Excerpt = meta; featured image is placed first in the body; tables use the Blogger scroll container + `.postBody` style block at the end of the body; no ILJ (manual links only) (§4.3, §10.5, §11, §14).
  6. **References format:** `- Source, "Title." raw URL` as plain text — Bongda forbids long raw URLs as visible text (§9.2). **v1.4 (5 Dec 2026):** the URL in each Reference entry is now wrapped in a link (`<a href="URL">URL</a>`); the visible text stays the raw URL. Owner-approved sweep 5 Dec 2026 linkified all live articles' References; the converter was fixed so new articles are born linkified.
  7. **Registrar price tables are always dated** with their check date in the article (§9.1, §14.1).
  8. **Domain risk is a named section of the standard** — lapse/recovery cost, premium renewal, renewal above registration, registry/sovereignty risk, two-year minimums, transfer rules, trademark (§9.4).
  9. **Example values `example.com` / `you@example.com`** fit the domains niche literally — carried from Bongda §10.1a (§10.1a, §10.6 rule 1).
  10. **Supporting media (§10.6):** seven LoD-only rules ordered by the owner 2 Dec ~02:10 — domain-tool screenshots; registrar price bar charts; domain lifecycle diagram; expired-domain decision tree; TLD origin map; pre-purchase checklist card; "Check it yourself" box + price-check date stamp.
  11. **QC: no-pre-gate pilot adopted 2 Dec ~02:17** (owner: "Sama seperti Bongda") — supersedes the v1.0 gate-first rule; see the v1.1 entry in this section (§0, §13.2).
  12. **Comprehensive standard adopted (v1.4, owner decision 4 Dec ~23:02):** LoD writing also follows the Comprehensive Article Standard (`~/workspace/your_files/standar-artikel-komprehensif.md`, 15 sections; Drive link anyone-with-link reader) — QC standard as a checklist from writing (not a gate); real photos expected, several per article where possible, empty slot where no photo of the subject exists. The LoD step-guide standard (`example.com`) still applies in step-guide sections. Where the comprehensive standard and this file disagree, the conflict is recorded here (§17) and this file governs until the owner decides otherwise.
- **House rules — one door:** new rules enter **through this file only**. Do not write a new rule in another file and claim it applies to LoD — if a rule in another file contradicts this file, this file governs until the owner decides otherwise, and the contradiction is recorded in §17.
- **Every change is recorded** in this section with the date + who decided it + what changed. **The version number rises with every change** (v1.0 → v1.1 for small changes/clarifications, v2.0 for big changes/restructuring).
