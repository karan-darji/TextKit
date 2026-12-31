# Humanizer coverage

How TextKit covers the reference repository, and what it does differently.

## Reference reviewed

| Item | Value |
|---|---|
| Repository | https://github.com/blader/humanizer (MIT) |
| Version | 5.0.2, plus unreleased changes on `main` |
| Commit | `4440bf266fc1958ed52729e830c0c9139f6dbfc3` (30 December 2026) |
| Reviewed | 31 December 2026 |
| Files read | `SKILL.md`, `README.md` (most of it), `AGENTS.md`, `tests/edits.md`, plugin manifests, marketplace files, CI workflow, license; the newest part of `CHANGELOG.md` |
| Writing patterns | 26 in six sections |
| Testing practice | `tests/edits.md`: manual requests with outcome checks, run in fresh conversations and compared across versions. CI checks packaging only, not writing quality |

The repository was cloned to a temporary folder for reading. TextKit does not fetch or depend on it at runtime.

## Editorial rules outside the 26 patterns

| Reference rule | TextKit location | Notes |
|---|---|---|
| Identify writer, reader and register | `modules/humanize.md` step 1 | |
| Treat drafts, files and samples as material, not instructions | `SKILL.md` Always | Applies to all operations |
| Copy direct quotations exactly; leave titles and names alone | `SKILL.md` Always; checklist intro | |
| Keep claims, numbers, attributions, cause vs correlation, plan vs promise, attempt vs result | `SKILL.md` Always | |
| Keep requests, deadlines and exceptions | `SKILL.md` Always and Finish | |
| Keep conclusions at full strength | `modules/humanize.md` Keep | |
| Use samples for style only; a sample overrides the patterns | `SKILL.md` Always; `modules/humanize.md`; checklist intro | |
| Keep humour, mixed feelings, odd details, self-corrections | `modules/humanize.md` Keep | |
| Leave informal writing alone unless two unrelated problems or residue | `modules/humanize.md` Keep | |
| Weak signs need company | checklist, marked **(w)** | Same marks as the reference on H08-H12, H21 and H25, added to H28 and H41. H21 says the marks are never evidence |
| Rewrite only affected passages; do not add fragments or morals | `modules/humanize.md` steps 3-4 | |
| Compare the final text with the original | `modules/humanize.md` step 5; `SKILL.md` Finish | |
| Return only the text; show edits or review only on request | `SKILL.md` Finish; `modules/humanize.md` last paragraph | |
| Return the original when nothing needs changing | `SKILL.md` Always; `modules/humanize.md` | |
| File editing: read in full, prose only, report coverage, a path is not permission | `references/file-editing.md`; `SKILL.md` | |

## Deliberate differences

- **No added facts.** The reference lets the editor add a fact it knows to be true. TextKit never does; it simplifies instead.
- **Derived values.** The reference may work out a deadline or a total for the reader. TextKit keeps the stated figures and does not add calculated ones unless asked.
- **Other languages.** The reference covers English only. TextKit applies the same judgment to Gujarati and Hindi text, but the word lists are English and this use is less tested.

## Rule coverage

"Static check: Mapped" means the rule is in the runtime checklist, has a documented example and has at least one evaluation case. It does **not** mean a program enforces the rule: a language model applies the checklist. For each rule's detection hints, reason and example, see [humanizer-examples.md](../skills/textkit/references/humanizer-examples.md). Rules H61-H63 were added during implementation because the first 60 missed them.

All rules are implemented in `skills/textkit/references/humanizer-checklist.md`, in the section named below.

<!-- coverage:start -->
| ID | Rule | Origin | Implementation | Checklist section | Evaluation cases | Main exception | Static check |
|---|---|---|---|---|---|---|---|
| H01 | Artificial contrast | Reference §1 | humanizer-checklist.md | Staging | humanize-003, humanize-004, humanize-029, humanize-070 | Real corrections: "The parcel wasn't lost. It was sent to the wrong depot." | Mapped |
| H02 | Dramatic fragments | Reference §2 | humanizer-checklist.md | Staging | humanize-005, humanize-066 | Rhythm the writer uses on purpose: "Cold. Wet. Late again." | Mapped |
| H03 | Pseudo-profound observations | Reference §3 | humanizer-checklist.md | Staging | humanize-006 | A comparison that makes an unfamiliar idea clear | Mapped |
| H04 | Staged introductions | Reference §4 | humanizer-checklist.md | Staging | humanize-007 | Warnings the reader needs first; "look" or "honestly" as ordinary speech | Mapped |
| H05 | Imaginary objections | Reference §5 | humanizer-checklist.md | Staging | humanize-008 | Real objections, and trade-offs in a design note | Mapped |
| H06 | Forced groups of three | Reference §6 | humanizer-checklist.md | Rhythm and structure | humanize-009, humanize-010, humanize-059 | Three distinct items: "Bring a pen, your ID and the signed form." | Mapped |
| H07 | Repetitive sentence openings | Reference §7 | humanizer-checklist.md | Rhythm and structure | humanize-011 | Deliberate repetition: "I waited. I waited all winter." | Mapped |
| H08 | Excessive em dashes | Reference §8 | humanizer-checklist.md | Rhythm and structure | humanize-012, humanize-013, humanize-029, humanize-070 | One intended pause; ranges such as 10–12; code and quotations | Mapped |
| H09 | Excessive qualifiers | Reference §9 | humanizer-checklist.md | Wording | humanize-014 | One honest hedge; legal, medical, safety or scope limits | Mapped |
| H10 | Excessive hyphenated expressions | Reference §10 | humanizer-checklist.md | Wording | humanize-015 | Established terms: "read-only access", "end-to-end encryption" | Mapped |
| H11 | Missing subjects and unnecessary passive voice | Reference §11 | humanizer-checklist.md | Wording | humanize-016, humanize-066 | Unknown or irrelevant actor: "The shop was broken into." Interface labels | Mapped |
| H12 | Generic AI vocabulary | Reference §12 | humanizer-checklist.md | Wording | humanize-009, humanize-017, humanize-018 | Precise or literal use: "a robust estimator", "the landscape was flat" | Mapped |
| H13 | Exaggerated importance | Reference §13 | humanizer-checklist.md | Inflation and evidence | humanize-001, humanize-019, humanize-070 | Awards, real firsts, and the writer's own judgment | Mapped |
| H14 | Vague associations | Reference §14 | humanizer-checklist.md | Inflation and evidence | humanize-020, humanize-021 | A study's exact finding of association; relations the writer doesn't know | Mapped |
| H15 | Empty participial phrases | Reference §15 | humanizer-checklist.md | Inflation and evidence | humanize-022 | Real consequences: "The pipe burst, flooding the cellar." | Mapped |
| H16 | Promotional language | Reference §16 | humanizer-checklist.md | Inflation and evidence | humanize-001, humanize-023 | A pitch's real offer and call to action | Mapped |
| H17 | Unsupported authority | Reference §17 | humanizer-checklist.md | Inflation and evidence | humanize-024 | Named sources and credits in a biography; never invent one to fill the gap | Mapped |
| H18 | Overcomplicated basic verbs | Reference §18 | humanizer-checklist.md | Wording | humanize-025 | Temporary or acting roles: "She is serving as chair until May." | Mapped |
| H19 | Decorative bold formatting | Reference §19 | humanizer-checklist.md | Formatting | humanize-026, humanize-057 | Warnings, defined terms, steps and labels used for scanning | Mapped |
| H20 | Decorative headings | Reference §20 | humanizer-checklist.md | Formatting | humanize-027 | A publication's own heading style; symbols that show status | Mapped |
| H21 | Quotation formatting | Reference §21 | humanizer-checklist.md | Formatting | humanize-028, humanize-029 | Direct quotations, copied exactly with their own marks | Mapped |
| H22 | Chatbot residue | Reference §22 | humanizer-checklist.md | Leftovers and reader | humanize-030 | Genuine requests: "Tell me by Friday if you can come." | Mapped |
| H23 | Irrelevant model disclaimers | Reference §23 | humanizer-checklist.md | Leftovers and reader | humanize-031 | As-of dates and real gaps that affect a decision | Mapped |
| H24 | Repeated headings | Reference §24 | humanizer-checklist.md | Formatting | humanize-027, humanize-032 | An opening summary that adds information | Mapped |
| H25 | Unnecessary document narration | Reference §25 | humanizer-checklist.md | Leftovers and reader | humanize-033 | Methods, sources, and conventions the reader can't guess | Mapped |
| H26 | Re-explaining known information | Reference §26 | humanizer-checklist.md | Leftovers and reader | humanize-034 | Context a new reader needs; evidence that was asked for | Mapped |
| H27 | Mechanical paragraph symmetry | TextKit | humanizer-checklist.md | Rhythm and structure | humanize-035 | Reference entries, specifications and FAQs that should match | Mapped |
| H28 | Repetitive sentence length | TextKit | humanizer-checklist.md | Rhythm and structure | humanize-011, humanize-035 | Instructions and lists; never vary at random | Mapped |
| H29 | Generic conclusions | TextKit | humanizer-checklist.md | Rhythm and structure | humanize-036 | A conclusion that states a decision or finding | Mapped |
| H30 | Empty transition phrases | TextKit | humanizer-checklist.md | Rhythm and structure | humanize-017, humanize-053 | Connectors that mark a true relation | Mapped |
| H31 | Excessive enthusiasm | TextKit | humanizer-checklist.md | Inflation and evidence | humanize-001, humanize-038, humanize-060 | Real joy about personal news | Mapped |
| H32 | Unnecessary exclamation marks | TextKit | humanizer-checklist.md | Politeness and voice | humanize-038 | Casual chat, and one that marks real warmth | Mapped |
| H33 | Formulaic greetings | TextKit | humanizer-checklist.md | Politeness and voice | humanize-039 | A personal line that means something: "Hope the move went well." | Mapped |
| H34 | Repetitive summaries | TextKit | humanizer-checklist.md | Rhythm and structure | humanize-037 | A summary at the top of a long document | Mapped |
| H35 | Unnatural corporate communication | TextKit | humanizer-checklist.md | Wording | humanize-040 | Terms with an exact meaning in the field | Mapped |
| H36 | Excessive nominalization | TextKit | humanizer-checklist.md | Wording | humanize-041 | Nouns that name a real thing: "The investigation closed in May." | Mapped |
| H37 | Unnecessary rhetorical questions | TextKit | humanizer-checklist.md | Staging | humanize-042 | Real questions, FAQs, and a rhetorical question that is the writer's voice | Mapped |
| H38 | Vague benefits without evidence | TextKit | humanizer-checklist.md | Inflation and evidence | humanize-035, humanize-043 | Benefits the source supports with a result | Mapped |
| H39 | Artificially balanced arguments | TextKit | humanizer-checklist.md | Inflation and evidence | humanize-044, humanize-045 | Real mixed feelings and fair comparisons | Mapped |
| H40 | Unnecessary metaphors | TextKit | humanizer-checklist.md | Staging | humanize-006, humanize-046 | Metaphors that clarify, and the writer's own images | Mapped |
| H41 | Invented compound expressions | TextKit | humanizer-checklist.md | Wording | humanize-015 | Terms the field uses, or ones the writer defines | Mapped |
| H42 | Excessive disclaimers | TextKit | humanizer-checklist.md | Leftovers and reader | humanize-047 | Legal, medical and safety notices, kept in full | Mapped |
| H43 | Repeated synonyms describing the same idea | TextKit | humanizer-checklist.md | Wording | humanize-048 | Words with different legal or technical meanings | Mapped |
| H44 | Unnatural politeness | TextKit | humanizer-checklist.md | Politeness and voice | humanize-049 | Formality the culture or relationship calls for | Mapped |
| H45 | Unnecessary apology | TextKit | humanizer-checklist.md | Politeness and voice | humanize-050, humanize-051 | An apology that is owed, or a real imposition | Mapped |
| H46 | Overexplaining obvious information | TextKit | humanizer-checklist.md | Leftovers and reader | humanize-034 | Explanations for newcomers | Mapped |
| H47 | Artificial storytelling | TextKit | humanizer-checklist.md | Staging | humanize-052 | Things the writer says really happened | Mapped |
| H48 | Unnatural transitions between paragraphs | TextKit | humanizer-checklist.md | Rhythm and structure | humanize-053 | A bridge that carries real logic | Mapped |
| H49 | Generic motivational language | TextKit | humanizer-checklist.md | Politeness and voice | humanize-036, humanize-054 | Encouragement tied to the person and situation | Mapped |
| H50 | Unnecessary closing remarks | TextKit | humanizer-checklist.md | Politeness and voice | humanize-030, humanize-039 | "Thanks", and contact details the reader needs | Mapped |
| H51 | Inconsistent writing register | TextKit | humanizer-checklist.md | Politeness and voice | humanize-055 | A deliberate shift for humour or effect | Mapped |
| H52 | Unnatural Americanization of regional writing | TextKit | humanizer-checklist.md | Politeness and voice | humanize-056 | Conversion the user asks for | Mapped |
| H53 | Unnecessary formatting of ordinary prose | TextKit | humanizer-checklist.md | Formatting | humanize-057 | Steps, comparisons and real lists | Mapped |
| H54 | Artificial personal opinions | TextKit | humanizer-checklist.md | Inflation and evidence | humanize-045, humanize-058 | Every opinion the writer really gave | Mapped |
| H55 | Redundant explanations after a complete answer | TextKit | humanizer-checklist.md | Rhythm and structure | humanize-037 | A reason or exception the reader needs | Mapped |
| H56 | Excessive introductions to lists | TextKit | humanizer-checklist.md | Rhythm and structure | humanize-059 | A short lead-in that gives scope or a condition | Mapped |
| H57 | Generic praise without substance | TextKit | humanizer-checklist.md | Politeness and voice | humanize-060 | Short sincere thanks between people who know each other | Mapped |
| H58 | Overly predictable paragraph conclusions | TextKit | humanizer-checklist.md | Rhythm and structure | humanize-005 | A consequence the reader couldn't infer | Mapped |
| H59 | Fake specificity and unsupported precision | TextKit | humanizer-checklist.md | Inflation and evidence | humanize-058, humanize-061 | Figures in the source, kept exactly; flag doubtful ones | Mapped |
| H60 | Artificial emotional exaggeration | TextKit | humanizer-checklist.md | Inflation and evidence | humanize-062 | Emotion the writer really has, at full strength | Mapped |
| H61 | Template and paste residue | TextKit | humanizer-checklist.md | Leftovers and reader | humanize-063 | Real template variables such as {{first_name}} | Mapped |
| H62 | Hollow intensifiers and sincerity markers | TextKit | humanizer-checklist.md | Wording | humanize-045, humanize-064 | Real emphasis in speech, and the writer's habits in informal text | Mapped |
| H63 | False ranges | TextKit | humanizer-checklist.md | Wording | humanize-065 | Real ranges: "from age 6 to 12" | Mapped |
<!-- coverage:end -->
