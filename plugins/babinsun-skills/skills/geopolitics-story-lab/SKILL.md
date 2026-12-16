---
name: "geopolitics-story-lab"
description: "Story and shot craft for geopolitics short videos: story brief, tension curve, table read, hook scoring, domino/two-ledger/countdown formats, shot grammar for map-led visuals, claim ledger and freshness check."
---

# Geopolitics Story Lab

Use this when writing or reviewing the script and shot plan of a geopolitics short (world news, conflict, trade, energy, elections, markets) told on 3D maps. It decides WHAT the story is and WHICH shot proves each line. It does not build the picture, voice or sound; the video pipeline does that afterwards.

**Inputs:** a chosen story, its sources, the tone and the platform. **Outputs:** `STORY.md`, a beat sheet with shot list, `claims.csv`, a scored hook, and a table-read result. Hand these to the build.

A story fixed on paper costs seconds; a story fixed after the 3D build costs hours. Do this before any picture work.

## 0. Script Review Protocol (the user's standing tasks; run in order on every video)
Say in the hand-off note that each part was done. Never skip a part because the story seems simple.

**A. Research brief (web search, to the research cutoff the user gives, otherwise today's date).** If the topic is a theme and not a story, choose the story from current news and say so. Find the evidence for: (1) what happened and when, (2) what the main actors publicly say they want, (3) the main obstacle or trade-off, (4) what is disputed or uncertain. Give source links, publication dates and a claim-to-source table that marks each source as original evidence, reporting or analysis. State the latest date actually verified, and flag any gap where a source is older or could not be opened in full. Never describe an older situation as current without checking, never invent a reference, and if a source cannot be read, say what material the user needs to paste.

**B. Three angles.** For each: the central question; the main actor and their objective; the obstacle or constraint; the strongest evidence-supported surprise; the answer the viewer will receive; and any misleading assumption in the angle. Recommend one on clarity, stakes, visual potential and strength of evidence, not sensationalism. When the user is present, stop here and wait for their choice before writing the script. When the run is unattended, take the recommended angle and say so at the top of the work.

**C. Hook review.** Write five distinct hooks for the chosen angle. Reject any that exaggerate the evidence, imply secret knowledge we do not have, promise an answer the script does not deliver, or are so vague they could describe almost any geopolitical event. Choose the strongest remaining hook, make it specific and easy to understand on first hearing, and explain why it accurately represents the story. Check every number and superlative in the hook against the claim ledger ("more than ever" is rejected unless the source says it).

**D. Script rules.**
- Open with the hook question (section 6) inside the first 5 seconds: no greeting and no channel introduction.
- One central question only.
- Short, natural spoken sentences, and each one adds information or advances the explanation.
- Build tension through real constraints and trade-offs.
- Answer the hook before the end. Never end on "What do you think?" in place of the promised answer.
- Keep attribution wherever removing it would turn a disputed claim into an asserted fact.
- Never invent motives, quotations, statistics or events, and never turn uncertainty into certainty for drama.
- If the sources do not support an interesting twist, do not invent one. Flag missing evidence before writing around it.

**E. Visual rules.** Pair the opening line with an immediately understandable visual. Use maps, labelled diagrams and sourced charts where useful. On-screen text adds clarity and does not repeat the narration. Mark each visual as archival or real footage versus illustrative AI visuals, and never fabricate footage that appears to document a real event. The package includes a shot-by-shot plan and a claim-to-source checklist kept outside the spoken narration.

**F. Novice-viewer edit.** Edit the script for a viewer who knows little about the topic. Tag each sentence with its job: hook, context, obstacle, evidence, complication or payoff. Remove sentences that repeat a job without adding information. Explain unfamiliar terms briefly. Move essential context earlier. Replace vague suspense with a concrete unanswered question. Preserve material qualifications and attribution. Keep the ending direct. Return the improved script and a short explanation of the changes.

**G. Duration check.** Estimate the spoken duration (about 2.5 words per second) and flag any section that feels rushed.

## 0b. Reference Video Learning (links this skill to channel-style-playbook)
Use when the user gives reference videos (Reels, Shorts, links) to learn from. Load `channel-style-playbook` first: it holds the formats A to J, the picture rules and the sound rules the reference is mapped onto.
1. Pull data: transcript, stats and a short-form watch report for each reference (vidIQ: `vidiq_video_transcript`, `vidiq_get_videos_by_ids`, `vidiq_watch_shortform_content`, then `vidiq_job_poll`). Say the credits used. Watch reports are AI scene notes and Hindi transcripts are auto-captions, so treat details as patterns.
2. Profile each video in one row: story shape, hook (first 5 s), where the turn lands, tension curve, cut rate, map and colour treatment, caption style, sound layers, ending or loop, what it does well, what NOT to copy (unsupported claims, invented numbers, false either/or, opinion stated as fact, leader likeness, partisan sign-off, tangents).
3. Map each profile to a playbook format (A to J). If it fits none, record a new format in the playbook with a shape, a use-when line and a not-to-copy line.
4. Write original scripts only: own words, own beat order, no copied lines, footage, music or likenesses. Run every script through section 0 (Script Review Protocol) and sections 1 to 12. Use the Claim Ledger so each claim is attributed.
5. Keep the learning in STYLE.md for the video, and return the profiles and the chosen format to video-studio.

## 1. Claim Ledger (first, before any script line)
Keep `claims.csv`: claim, number and unit, source 1, source 2, source date, confidence, beat number.
- `confirmed` = two independent sources or an official record.
- `reported` = one credible outlet.
- `claimed` = one party says so.
No beat is written around a fact without a row. `reported` and `claimed` items are attributed out loud and drawn in the dashed or hollow style (see Shot Grammar). Never invent or paraphrase a quote from a real leader as if it were said.

## 2. STORY.md (one page)
1. **Spine:** "[Actor] wants [X], but [obstacle], so [risk]." The actor is a country, role, city or commodity, never a trend.
2. **Human anchor:** one concrete person-type with a verified number (a trucker's diesel bill, a farmer's fertiliser price, a port worker's shifts).
3. **The Question** the viewer carries, in one sentence, and **the Answer**, held until about 65 percent.
4. **The Turn:** the reframe that changes how the viewer sees it.
5. **Quotable line:** 10 words or fewer.
6. **Last image:** echoes the first image with a changed meaning.
7. **Not-this:** what the video deliberately leaves out.
8. **Each side in one line:** what it wants and what it stands to lose, so the story stays neutral.
9. **What is new here:** the fact, number or consequence the trending videos did not carry. Say it at least once in the video.

## 3. Compress, then expand
Write the story in one sentence, then as about 75 words (30 seconds), and only then expand to the length it needs. If the 30-second version has no turn, the long one will not either.

## 3b. Short, sharp, one question (length and pace)
The default Short is 30 to 45 seconds, about 80 to 110 words. Go to 60 seconds only when the story cannot land sooner. Never pad.
- **One question, one answer.** The question is asked in the first 5 seconds (aim for 3) and answered before the end. No second topic.
- **Seven beats at most.** One new fact per beat. Each beat is one sentence of 10 words or fewer.
- **Answer by 65 to 75 percent,** then one closing line that gives the answer in plain words plus the quotable line. The last second never opens a new question.
- **Cut test:** read each line aloud and ask "does the answer still make sense without it?" If yes, delete it. A sentence that only sets up the next one goes.
- **Specific beats vague:** a named actor, place, number and date beat any "tensions are rising" line. Round the numbers, keep one hero number.
- **Confident, not loud:** no filler, no hedging stack. Keep one attribution or doubt line where removing it would turn a claim into a fact.

## 4. Beat sheet
One row per beat: number, words, seconds (about 2.5 words per second), feeling, intensity 1 to 5, the single new fact, loop opened or closed, visual proof (a shot from the grammar below), sound. One new fact per beat. The picture must prove the line even with captions hidden.

**Tension curve:** plot the intensity column. It must not be flat and must not only climb. Put one breather (a lower beat, often the human anchor or a small joke) just before the turn, peak at the turn, and release in the last 10 percent.

**Explain with devices, not statistics:** every hard idea gets one: a scale comparison (equal to something the viewer knows), a per-person cost (per litre, per month, per family), a before and after, or a "if this closes, then..." chain. One hero number per video; round the rest.

**Doubt beat:** one honest line on what is unknown or disputed ("Nobody outside the room knows whether..."). Use only real unknowns, never invented suspense.

**Voice and picture disagree on purpose:** the voice says the claim, the picture shows the consequence. Never caption exactly what the voice says over a picture that only repeats it.

**Silence is a tool:** a 0.3 to 0.6 second gap with the music ducked before the turn and before the last line.

## 5. Formats (pick one, rotate so it is not used three times in a row)
Copy the shape, never any channel's lines.

**E. Domino (consequence chain)** for a distant decision that reaches the viewer's wallet. Hook starts at the END of the chain in the viewer's life (a price, a bill, a shortage, one number). Walk back in at most 5 links, each one "because" or "so" with a ripple to the next place. The hidden link nobody talks about lands at about 65 percent. End back in the viewer's life with changed meaning, plus the next date or signal to watch.

**F. Two ledgers (who gains, who loses)** for tariffs, sanctions, deals and elections. Hook is the surprising winner or loser as a fact. Two colour-coded cards fill as the voice speaks, equal time for each side. The turn is the third party not on the cards who benefits or pays. End on one neutral question the viewer can answer in the comments, and the quotable line.

**G. Countdown (a decision is coming)** for a vote, deadline, summit or ruling. Hook is the date and the stake in one line. Two or three beats of background at most. Then two or three scenarios, each with who wants it, odds only as reported by named sources (never invented probabilities), and what it changes for the viewer. Name the one early signal to watch. End on the date.

**Choosing:** prices or daily life = E; deal, sanction or election = F; anything with a deadline = G; otherwise use the Last-24-Hours, rhyme-list, conversational or story-epic formats from `channel-style-playbook` when it is installed.

## 5b. Voice modes (pick one per video, rotate)
The story, ledger and question-first hook stay the same in every mode. Only who speaks and how changes. Record the mode in STORY.md.

**Mode 1, Narrator (default):** one steady voice asks the question, then answers it.

**Mode 2, Duo (two countries talk):** two country balls or role figures face each other on the map, each with its own voice, flag colour and name badge (no leader likeness).
- **Country A, the asker,** stands for the viewer. A voices the hook question in the first 5 seconds, and again as a short push-back once or twice ("so why isn't it cheaper?").
- **Country B, the answerer,** tells the story as evidence, one fact per line, in the format's order (E, F or G).
- **Shape:** A asks (hook) > B gives the first fact > A pushes back > B gives the complication > A reacts at the turn > B gives the answer > A closes with the quotable line.
- **Lines of 10 words or fewer,** A's lines shorter than B's. Never more than 3 lines in a row from one side.
- **Facts stay attributed.** A country may only voice what its government publicly says, labelled as its stated position ("Iran says..."), never an invented quote or a private motive. Claims from `reported` or `claimed` rows are said as such. When A and B are the two sides of a dispute, each gets its stated position with equal time and weight.
- **Picture:** speaker highlighted, speech bubbles in the side's fixed colour, the camera cuts to the map for each fact, then back to the speakers. Two distinct voices (audition both on the hook and the turn).

**Mode 3, Deadpan sarcastic narrator:** the same one voice with dry irony.
**Mode 4, Object speaks:** a commodity or a place (oil, a strait, a currency) asks or answers in character.
**Mode 5, Myth vs fact:** a cheerful myth, then the evidence overturns it.

**Sarcasm rules (any mode):**
- A seasoning, not the meal: at most one sarcastic line per 10 seconds.
- Target situations, policies and ironies. Never ordinary people, victims, ethnic or national groups, or a real person's appearance.
- Sarcasm never changes a fact, a number or an attribution. The fact line is always plain.
- If a line needs the sarcasm to make sense, rewrite it. If the topic involves deaths or suffering, drop the sarcasm for that beat.

## 6. Hook A/B (question-first)
**Every video opens with a question.** It is the first spoken sentence and the first on-screen text, within the first 5 seconds (aim for 3), 12 words or fewer, in words a stranger understands on one hearing. In Duo mode, Country A asks it.

A hook question passes only if all six are true:
1. **Specific:** it names a real actor, place, number or event. It could not be asked about any other story.
2. **A contradiction or a cost:** two true facts that seem to clash, or a price the viewer pays. This is what makes it hard to scroll past.
3. **The viewer cannot answer it** and feels they should know.
4. **The video answers it,** with evidence in the ledger. Never a question the script dodges.
5. **Not a yes/no teaser,** not "Is World War 3 coming?", not secret-knowledge bait ("What they don't want you to know").
6. **No exaggeration:** the question does not claim more than the evidence shows.

Five question shapes to write from (copy the shape, not the words):
- **Paradox:** "Why is [price/number] falling while [the thing that should raise it] is happening?"
- **Impossible:** "How can [actor A] do [X] when [fact that blocks it]?"
- **Who pays:** "Who actually pays for [decision] and why is it not [obvious party]?"
- **Hidden link:** "What does [distant event] have to do with [viewer's bill]?"
- **Two claims:** "[Side A] says X. [Side B] says Y. Who is right?" (only when the ledger can answer)

Bad and good, for the same story: Bad: "Big news from the Middle East today." Bad: "Is this the end of the oil era?" Good: "Why is oil getting cheaper while tankers near Hormuz are still being attacked?"

This question-first rule overrides the hook lines in formats E, F and G: phrase each as a question and keep the format's structure after it. Frame 1 shows the thing the question names, with the key number on screen.

Scoring and rewrite loop:
Write 5 openings. Score each 1 to 5 on: stake, specificity, curiosity gap, plain words, match to thumbnail and title. Take the best (average 4 or more). If none reach 4, rewrite; do not ship a weaker hook.
Sentence 1: the question, 8 to 12 words. Sentence 2: the stake or the number that makes it matter, which opens the loop. Then go straight into the first fact. If a stranger would not stop scrolling on sentence 1 alone, rewrite it. Never open with a greeting, the channel name, "today we're going to talk about", a date, or history before the stakes.

## 7. Table read (before any picture)
Give only the script, with no visuals, to a fresh sub-agent that plays a distracted scroller (or re-read it cold after a break and say so). Ask: (a) retell the story in one sentence, (b) at what second would you swipe away, (c) which line would you repeat to a friend, (d) what confused you. If the retell is wrong or missing, the spine is broken: fix it and read again once.

## 8. Cut pass
Cut 20 to 30 percent of the words after the table read, so the final script lands at the length in section 3b. Delete sentences that only set up the next one and every adjective that argues a side. Average sentence under 10 words, plain words, contractions.

## 8b. Eye-catching rules (first frame to last)
- **Frame 1 moves and carries the question:** a push-in or pull-back on the subject, the question as large on-screen text of 6 words or fewer, one hero number visible.
- **Pattern interrupt every 1.5 to 2.5 seconds:** a camera move, a prop pop-in, a counter tick or a colour change. Never a static map for more than 2.5 seconds.
- **One focus per frame:** one colour pop on a dulled base, at most 3 text elements on screen, nothing that competes with the caption.
- **Make the answer visible:** the payoff beat is the biggest move of the video (see Turn in Shot Grammar), with the answer in 6 words or fewer on screen.
- **Loop the ending:** the last frame echoes the first so the video replays.

## 9. Shot Grammar (pick the shot from the job the beat does)
| Story job | Shot |
|---|---|
| Hook, stake | Tight push-in on the one object or place the first sentence names, key number already on screen in frame 1 |
| Show scale | Pull-back from the pin to the region, then the globe, then back (a wow beat) |
| Show control or dependence | Chokepoint close-up with flow lines whose thickness equals volume |
| Show cause and effect | Ripple ring spreading from the event along real routes, each hop timed to the word |
| Show who stands where | Sides colour-coded and held for the whole video, with a flag-colour and name badge (no leader likeness) |
| Show change over time | Date badge plus split before and after on the same camera angle |
| Show cost to the viewer | Cut from the map to a price ticker or receipt card in the viewer's currency, then back |
| Show proof | Cited document, filing or news-page close-up with the source name, 1 to 3 seconds |
| Show uncertainty | Dashed route or hollow marker plus the word "reported" or "claimed" |
| Turn | The biggest camera or graphic move of the video, a silent 0.3 to 0.6 s before it, the quotable line over it |
| Ending | The first shot's framing again, changed by what the viewer now knows |

**Visual grammar for truth:** solid line or filled marker = confirmed; dashed or hollow = reported or claimed; neutral hatched fill = disputed. Use it identically in every video.

**Human-to-map rhythm:** never more than 3 map beats in a row without a human or real-world cut-in (a price, photo, document, or the anchor as a cartoon role figure).

**Shot list fields per beat:** start and end time from word timestamps, shot type, camera (start, end, easing), map layers on and off, marks, counter values with units, caption words, sound layers. Build the turn and the first frame first.

## 10. Animatic gate
After the voice exists, cut an animatic at 540x960: stills or grey boxes, the voice, captions, placeholder hits. Watch once. No beat runs long, the turn lands where STORY.md says, the pauses breathe. Only then start the full 3D build.

## 11. Freshness gate
Re-run a news search right before the build and again right before delivery. If a number, decision or date moved, update the script, the ledger and the picture, and say what changed. Show "as of <date, time IST>" in the on-screen source line.

## 12. Review checklist (use when scoring a finished cut)
- Can the story be retold in one sentence after one watch?
- Does the tension curve have a breather before the turn and a peak at the turn?
- Is there a doubt beat, a quotable line, and a last image that echoes the first?
- Does every claim have a ledger row, and is every `reported` or `claimed` item attributed and drawn dashed?
- Does each side get its reason, with equal weight?
- Does the "what is new here" line appear?
- No copied wording, beat order, visuals, music or likenesses from any other video.
- Are the numbers on screen the same as in the voice, with the right unit?

Finish by writing what you checked. Never self-certify without evidence.