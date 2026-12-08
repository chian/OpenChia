# Message edit cases: nano-graphrag

Mined 2026-12-07 from `/home/chia/repos/nano-graphrag` with read-only git. The
history on `main` squashes 2026-08-28 to 2026-09-11 into `5a6149d` ("Method
loop separation (#1)"); the commits inside it (`261dd5b`, `e604cbd`,
`b04aa19`, ...) are still in the object store through the reflog and are cited
by their own ids. Commits from 2026-08-28 on carry one-line messages with no
body; their "why" is in docs, comments and the owner's prompts. Commit times
are the author's (-0500). Prompt times are as given in
`docs/openchia/episode_message_passing_sources.md`. `[...]` marks lines left
out of a quote; nothing inside a quote is reworded.

### 2026-07-05 29d66ce question_pipeline/strategy.py
- Which message: go to go (the table-fill loop's next deficit-planning prompt).
- Trigger: commit message: "Prioritize concrete table fill deficits" (no body). Owner's prompt, 2026-07-05 12:51: "but I don't want you to manually steer it. I want systematic ways of improving this mode of the code. Just to be sure, this is a separate mode of the query code that focuses on filling in information (rather than just answer a question). Can you make sure this is clear in the code and CLI args? And then come up with a plan to change the way this algorithm operates so that each round is more successful (based on what you learned so far). Eventually when we get this down, we will test on a new question :)"
- What the run or review showed: not recorded.
- Before:
```
UNMET TARGETS JSON:
{json.dumps(deficits, indent=2, default=str)[:6000]}

Produce up to {n} focused searches that are likely to add rows for the unmet
target families. Cover every target in UNMET TARGETS at least once before
adding a second query for any target. Each query must map to one target.
```
- After:
```
UNMET FILL DEFICITS JSON:
{json.dumps(deficits, indent=2, default=str)[:6000]}

Produce up to {n} focused searches that are likely to fill the highest-priority
missing pieces. Prefer high-priority deficits, but diversify across target
tables and deficit types when several deficits have similar priority. [...]
# task metadata (pipeline.py):
+                "missing_fields": target.get("missing_fields", []),
+                "anchor_values": target.get("anchor_values", {}),
+                "evidence_gap": target.get("evidence_gap", ""),
```
- The planner is shown fill deficits of partial rows (missing fields, anchor values, evidence gap) instead of count targets it should add rows for.

### 2026-07-21 31a2a29 question_pipeline/strategy.py
- Which message: go to go (what the next deficit-planning prompt is told to use of earlier attempts).
- Trigger: commit message: "Add prompt-arm table-fill search evolution" (no body). `docs/TABLE_FILL_PROMPT_MUTATION_EXPERIMENTS.md`, added in the same commit: "This is the implementation checklist for converting target-deficit search from isolated query generation into prompt-mutation experiments." Prompt not identified.
- What the run or review showed: not recorded.
- Before:
```
Use each deficit's strategy_history to avoid stalled search behavior. If earlier
queries for a deficit accepted no sources, produced only duplicates, or returned
errors, mutate the next query by changing terminology, changing specificity, or
aiming at a different source shape.
[...]
  "queries": [ {{ "query": "search text", [...] "rationale": "why this can add missing rows" }} ]
```
- After:
```
A prompt arm is one explicit delta in how to phrase searches for the same
deficit. Mutate one thing per arm: the expected source shape, the external
terminology, the anchoring breadth, or the context qualifier emphasis. Use
previous arm contrast, accepted-source terms, matched needs, missing needs,
search-result samples, rejection reasons, failed query terms, and exhausted
operators to choose arms whose results will be informative relative to prior
arms.
[...]
          "prompt_delta": "what search-phrasing change this arm tests",
          "hypothesis": "why this arm should find non-overlapping useful evidence",
```
- The planner is now told to read the relevance judge's matched and missing needs, rejection reasons and arm contrasts from earlier attempts, and to answer in arms, each stating its change and hypothesis.

### 2026-08-17 0ea31fd question_pipeline/strategy.py
- Which message: go to go (deficit catalog and coverage state shown to the next planning call).
- Trigger: commit message: "Prompt payloads window instead of clipping; disclose what a run measured" [...] "A payload that does not fit has two honest responses: send less of it, or send it in more calls. Sending less requires a claim about what was removed, made by code that cannot see the answer." [...] "Windows are unioned *within* the round rather than spread across rounds." (docstring) Prompt not identified.
- What the run or review showed: "strategy clipped the deficit catalog to 6000 characters and the coverage state to 4500." [...] "followup_queries and assess_answer sent whole answers instead of the first 1500/2500 characters — the live run's answer measured 8165, so "insufficient, gaps remain" was partly a report about the scissors."
- Before:
```
CURRENT COVERAGE STATE JSON:
{json.dumps(goal_context, indent=2, default=str)[:4500]}

UNMET FILL DEFICITS JSON:
{json.dumps(deficits, indent=2, default=str)[:6000]}
```
- After:
```
CURRENT COVERAGE STATE JSON (complete and unabridged):
[...]
UNMET FILL DEFICITS JSON (window {stamps["window_index"] + 1} of {stamps["window_count"]}, {len(window)} deficits, complete and unabridged):
[...]
    windows = window_items(deficits, budget=_DEFICIT_WINDOW_BUDGET)
    for index, window in enumerate(windows):
        planned = await _plan_deficit_window(
```
- The planner gets the whole coverage state and every deficit, split across as many labelled calls as needed, instead of the first 4,500 and 6,000 characters.

### 2026-08-17 a40bc16 question_pipeline/goals.py
- Which message: go to go (which missing columns a deficit carries into the next planning prompt).
- Trigger: commit message: "Chao1, count targets and column deficits stop reporting fabricated numbers" [...] "Several measurements failed open: a missing measurement was rendered as a number, and downstream could not tell it apart from a real one." [...] "goals.py: _top_missing_columns kept the worst N columns, and columns tied on missing count were ordered by name. A column below the cut is never searched, so it stays empty, so it stays tied, so it is below the cut again next round — unreachable at any number of rounds." Prompt not identified.
- What the run or review showed: "On one recorded run thirty-one columns tied at zero fill competed for eight places and capitalisation decided which indicator column surfaced." [...] "_fill_candidate_columns scanned rows[:200]; measured on the live round-2 table (303 rows, 206 filled columns) that hid 116 columns, 56% of the table, including country, deaths_reported, damage and displaced_people."
- Before:
```
-    missing_fields = tuple(_top_missing_columns(rows, key_columns, limit=6))
-        _top_missing_columns([row for _, row in gapped], columns, limit=8)
-def _top_missing_columns(
-    rows: list[dict[str, Any]],
-    columns: Sequence[str],
-    *,
-    limit: int,
```
- After:
```
+    missing_fields = tuple(_incomplete_columns(rows, key_columns))
+    missing_fields = tuple(_incomplete_columns([row for _, row in gapped], columns))
+def _incomplete_columns(
+    """Every column with at least one missing cell, worst first. No truncation.
```
- Each deficit names every column with a missing cell, not the first six or eight by count and then by spelling.

### 2026-08-31 261dd5b question_pipeline/search_memory.py
- Which message: go to go (the search memory a later planning prompt reads).
- Trigger: commit message: "Close Phase 1 round removal and Phase R bindings" (no body). Owner's prompt, 2026-08-31 16:07: "for #3, there is no such thing as round index. WTF. We just went over this. [...] I remember now that we were giong to use an episode tree and not rounds for tracking." [...] "for #6, first of all round_index DOES NOT EXIST OR SHOULD NOT EXIST. So stop it with that. Second of all, it sounds like you know exactly what info you need to keep track of the iterative search loop. So shouldn't you just do it? Why is this unresolved?"
- What the run or review showed: `docs/CONTROL_LAYER_BUILD.md` at this commit: "a third live text chain, the judge's `matched_needs`/`missing_needs` reaching `strategy_state._memory_terms` and being concatenated into the literal next query — a mechanism the tree already documents at `progress_judge.py:173-176`."
- Before:
```
-            "round": outcome.get("round_index"),
-            "matched_needs": _top_counter(
-                _counter_from_decisions(relevance, "matched_needs"),
-            "missing_needs": _top_counter(
-            "offtopic_axes": _top_counter(
-            "failure_modes": _top_counter(
-            "better_search_cues": _top_counter(
-            "avoid_cues": _top_counter(
-            "post_round_observed_delta": metadata.get("post_round_observed_delta"),
```
- After:
```
+            "sequence": int(sequence),
+            "episode_id": str(outcome.get("episode_id") or ""),
+            "post_episode_observed_delta": metadata.get("post_episode_observed_delta"),
+            "post_episode_table_row_hits": metadata.get("post_episode_table_row_hits"),
+        # ``sequence`` is the outcome's position in the stream this memory was
+        # built from [...] never a continuation offset,
+        # never an artifact identity, and never emitted as a global counter.
```
- Each remembered attempt is keyed by its Episode and arrival order instead of a round number, and the relevance judge's need and cue counters no longer enter the memory.

### 2026-09-09 e604cbd question_pipeline/pipeline.py
- Which message: up and go to go (what a finished strategy leaves for the run's next strategy proposal).
- Trigger: commit message: "Unify episode acquisition and logical-slot credit" (no body). New docstring: "Completed strategy outcomes are post-verdict observations: they shape only the next sampled strings and cannot revise any completed credit, estimate, or verdict." Prompt not identified.
- What the run or review showed: not recorded.
- Before:
```
        can reach a branch by construction. It deliberately does NOT draw from
        `strategy_memory` records, so the page gate's `matched_needs` / [...]
            "completed_strategies": [
                {
                    "scope_key": decision.get("scope_key"),
                    "strategy_family": decision.get("strategy_family"),
                    "units_consumed": decision.get("units_consumed"),
                    "ended_by": decision.get("ended_by"),
                    "distinct_credits": (decision.get("curve") or {}).get("distinct"),
that appear in the run view. Order your proposals by how different you judge
them to be from the strategies already opened, most different first.
```
- After:
```
            "completed_strategy_outcomes": list(
                self.provider_binding.strategy_learning_history()
# shape of one outcome (keys): strategy_key, strategy_family, seed_queries, ended_by, end_reason,
#   searches_completed, distinct_findings, incidence_estimate, findings_by_column,
#   volume_credit, searches[{query, provider_results, processed_pages, unprocessed_pages,
#   sources_acquired, duplicate_urls, skipped_by_reason, error, ended_by, distinct_findings,
#   credit_occurrences, repeat_occurrences, ...}], totals{...}, acquired_source_titles
Use the completed strategy outcomes as empirical memory. [...]
that appear in the run view. Order proposals by expected marginal contribution
of distinct evidence to the observed deficits, highest first. Semantic novelty
is a constraint, not the objective: [...]
```
- The run's proposer gets each finished strategy's per-query yields, repeats, failures and per-column findings, and is told to rank by expected new evidence rather than by distance from what was tried.

### 2026-09-10 b04aa19 method_loop/episode.py
- Which message: up (child to parent) and down (parent to child).
- Trigger: commit message: "Separate Episode control and nested messages" (no body). Owner's prompts: 2026-09-10 04:57: "[...] I also don't see a generic method for passing informaiton from child to parent and vice-versa." 2026-09-10 05:02: "[...] Third point I have a question on. What does "parent recieves FULL record" mean? The design is explicitly that the parent does not recieve the full record. The fact that you wrote that worries me. The point of the EpisodeRecord is to extract key bits of information that the parent needs to use to steer without any polluting details." 2026-09-10 05:05: "To be clear the child information should contain what is needed in the Parent update prompt (does that make sense?) EpisodeRecord is a good name for tracing what happened. i would suggest you use a different name for Message Passing (which is what is giong on between child and parent)"
- What the run or review showed: the README written 40 minutes earlier (5cf2208, 04:32): "The child returns its distinct accepted results by column. The parent treats the completed child as one unit and recalculates its own counts, estimates, and decision. [...] The full child record is stored inside the parent's unit record."
- Before:
```
class EpisodeView:
    """Read-only running state of the episode a source feeds.
    [...]
    units: tuple[UnitRecord, ...]
    curve: IncidenceEstimate
    verdict: ControllerVerdict
# docs/ACQUISITION_LOOP.md: source is a **proposer** that reads the run's view
#   (the finished strategy episodes' records, as text)
```
- After:
```
class EpisodeRequest:   """The compact information a parent supplies when it opens a child."""
    input: Any = None
    prompt_context: Any = None
class EpisodeUpdate:    """The compact information a completed child returns to its parent."""
    record_id: str
    controller_input: Any
    prompt_context: Any = None
class EpisodeView:      """The compact running state visible to one Episode's source."""
    updates: tuple[EpisodeUpdate, ...]
    controller_state: Any
    request: EpisodeRequest
#   to_parent: Compressor?   # EpisodeRecord -> EpisodeUpdate. The binding
#                            #   decides what the parent controller and prompt need
```
- The parent's source sees one compact update per finished child, split into a number for its controller and a binding-chosen prompt context, and no longer sees the children's full records.

### 2026-09-11 6e01d40 question_pipeline/episode_bindings/page_binding.py
- Which message: down (what children a page can open) and go to go (what the page's next pull sees).
- Trigger: commit message: "Add branching table episode binding" (no body). Owner's prompt, 2026-09-11 05:52: "help me plan how this would work in a lexical way or with very few LLM calls to recognize or isolate tables. The goal of the lexical sorting is to densify information compared to effort. you have the right requirements. this likely belongs at the page level as you said, before the chunk child is called. perhaps even the page parent needs to be allowed to launch two different children (table and regular chunk)."
- What the run or review showed: not recorded.
- Before:
```
class LexicalProbeSource:
    """Propose one query per pull, after observing every prior probe."""
    async def next(self, view: EpisodeView) -> Episode | None:
        remaining = self._state.remaining_chunks()
        [...]
                proposal = await self._propose(
                    outline=self._state.outline,
                    previous_probes=tuple(self._state.probe_history),
```
- After:
```
class PageChildSource:
    """Open table Episodes, then lexical probes over non-table text."""
    async def next(self, view: EpisodeView) -> Episode | None:
        if self._next_table < len(self._table_regions):
            region = self._table_regions[self._next_table]
            self._next_table += 1
            return self._make_table(region)
        [...]
    """Expose a lexical probe result; table queries update their own source."""
```
- A page now opens one child per detected table, in a fixed order before any probe, and its probe proposer still sees only the outline and earlier probes.

### 2026-09-28 53de0a8 question_pipeline/utilities/search.py
- Which message: go to go (the run's strategy prompt) and up (what the deficits carry).
- Trigger: commit message: "refine nested episode steering and control" (no body). Owner's prompts: 2026-09-26 02:41: "i am concerned why the hypervolume allowed 160 wildfires but only 8 and 28 of the other info at some point. that seems wrong. hypervolume scoring should have steered over to other strategies targetting better" 2026-09-26 02:51: "WTF would you say HYPERVOLUME STEERING? That's a stupid ass prompt" 2026-09-26 02:52: "what is the info being summarized for that strategy parent now? the prompt is better sure, but make sure the info the parent is getting matches / NO, fucking edit it right you dipsit - stop fucking passing me every little thing"
- What the run or review showed: the owner's 02:41 prompt above (160 of one kind of row against 8 and 28 of the other fields).
- Before:
```
Propose searches that are likely to add distinct findings for the observed
deficits. [...]
that appear in the run view. Order proposals by expected marginal contribution
# tables.py, deficit anchors:
-        anchor_values = _anchor_values(row, columns)
-    limit: int = 8,
-    for column in columns:
-        if len(anchors) >= limit:
```
- After:
```
Treat the requested result as a whole, not as a contest to produce the most
rows. Finding more subjects is low value when those rows mostly repeat fields
that are already well populated while other requested fields remain sparse.
Use `observed_deficits` together with the completed strategies'
`findings_by_column` and measured `volume_credit` to decide what information the
next search should seek.
[...] When `observed_deficits` is non-empty, every
proposal must name one or more of their `id` values, and its query seeds must
visibly address the corresponding missing fields and anchors.
+        named_anchors = _identity_anchor_values(row, identity_anchors)
+    """Materialize only the identity evidence explicitly named by the contract."""
```
- The strategy prompt now names per-column findings against sparse fields as the basis for the next search, and each deficit carries the contract's declared identity anchors instead of its first eight populated columns.

### 2026-09-28 53de0a8 method_loop/episode.py
- Which message: down (what every child is handed when it opens) and up (what the update must carry back).
- Trigger: commit message: "refine nested episode steering and control". Owner's prompt, 2026-09-26 14:10: "[...] This means writing Jev classifier calls into the pre-processing before decision making. This is a little problematic b/c it should only be done once at the start of the parent episode and so far we've made everything into a loop. So this injures the cleanness of the structure is my worry. I don't want to go back to spaghetti code, so if we make this change, I'd like to make this change globally defined so that the episode loop can take in such information gathering requests at the start in a generic way. [...]" 2026-09-27 10:16: "Now let's think this out. If I were, for example, to use Jev to classify and provide information at the start alongside with the goal setting, how would this work? [...]"
- What the run or review showed: not recorded.
- Before:
```
class EpisodeRequest:
    input: Any = None
    prompt_context: Any = None
class EpisodeUpdate:
    record_id: str
    controller_input: Any
    prompt_context: Any = None
```
- After:
```
class EpisodeRequest:
    goal: EpisodeGoal          # objective, result_contract, task_context, parent_goal_id, goal_id
    input: Any = None
    prompt_context: Any = None
class EpisodeUpdate:
    record_id: str
    goal: EpisodeGoal
# docs: The first `source.next(view)` call is the Episode's initial planning step: the
# Goal and starting context are present and prior updates are empty. [...]
# A binding may prepare deterministic starting context before the Episode opens,
# but that preparation is not a unit, earns no credit, and does not advance the
# controller.
```
- Every child is opened with an immutable Goal that names its parent's Goal and inherits the root task context unchanged, may be given starting context before its first pull, and its update must return the same Goal.

### 2026-09-28 53de0a8 question_pipeline/episode_binding/report_binding.py
- Which message: go to go (from one report window to the next inside one report Episode).
- Trigger: commit message: "refine nested episode steering and control". Owner's prompts: 2026-09-26 04:22: "You made this sound good but it lacks details. like sure it will iterate and find info and go from chunk to chunk. how? how will it retain info scanning across chunks? details matter here. there is still a context length. [...]" 2026-09-26 04:23: "i mean i suppose you can try to use like a 1M token model in that episode and if text bigger than 1M, you can try big chunks and summaries. I'm just spitballing. [...]"
- What the run or review showed: not recorded.
- Before: no report Episode; prose was read only by lexical probes over ranked chunks, each probe proposer shown `outline` and `previous_probes`.
- After:
```
REPORT_WINDOW_TEXT_CHARS = 1_000_000
PARENT'S OBJECTIVE FOR THIS REPORT READING:
{objective}

COMPACT MEMORY FROM EARLIER WINDOWS OF THIS SAME REPORT:
{json.dumps(dict(previous_memory), ensure_ascii=False, default=str)}
[...]
Return an updated compact memory that retains only information useful for
resolving later sections: subject identities and aliases, dates and locations,
relationships among mentions, unresolved links, and exact short evidence
quotes with their source_chunk_ids. Preserve relevant earlier memory. The
memory is working context only: it is not accepted evidence and earns no
credit.
```
- A report reading carries a model-written memory with chunk ids from each window to the next, plus the parent page's objective, and the memory is barred from counting as evidence.

### 2026-09-28 53de0a8 question_pipeline/episode_binding/web_search_binding.py
- Which message: down (what the search parent is told before it chooses which page to open).
- Trigger: commit message: "refine nested episode steering and control". Owner's prompts: 2026-09-27 10:31: "[...] These kinds of decisions don't belong to the child to figure out when to skip itself, they belong to the parent in this mechanic. it is the parent the oversees what children should run and so it is the parent that needs this info on what children to run at all, right?" 2026-09-27 10:36: "let's do that. the search parent for page should have the info from Jev before it launches pages. Right now it only has the relevance ordering from the search engine itself and it deterministically goes down those, right?" 2026-09-27 10:39: "that determinisim worked while there was no other decision basis, but now let's make search more like run or search_strategy or like page itself. i.e., there are decisions to be made from information. [...] Let's make it rank of page and probability of having the info we want based on search goal. [...]"
- What the run or review showed: the owner's 10:36 prompt above.
- Before:
```
    def next(self, view: EpisodeView) -> Any:
        [...]
        if self._next_rank >= len(self._results):
        [...]
        result = self._results[self._next_rank]
        self._next_rank += 1
        return self._make_page(self._task, result, self._next_rank)
```
- After:
```
SEARCH EPISODE GOAL:
UNPROCESSED PAGE CANDIDATES:
PREVIOUS PAGE CHILDREN AND THEIR MEASURED RESULTS:
Each candidate contains its original provider rank and a Jev probability that
the page can contribute to the Search Goal. These are measurements for your
planning, not a rule that the largest probability must be selected. Use the
candidate's title, description, provider rank, Jev assessment, and the realized
results of previous Page children to choose the next Page worth processing.
[...] You choose which Page to try; you never decide whether
the Search continues or stops.
```
- The search parent, instead of taking pages in provider order, is shown the Search Goal, every unprocessed page's rank and Jev probability, and the measured results of pages already read, and a model chooses the next page.

### 2026-09-28 53de0a8 question_pipeline/episode_binding/page_binding.py
- Which message: down (what the page parent is told before it chooses a child) and go to go (prior children's results).
- Trigger: commit message: "refine nested episode steering and control". Owner's prompts: 2026-09-26 04:22: "[...] and PageChildSource should definitely not be hard coded to do anything but do what the parent node decides. parent node gets a prompt that let's it choose a child from among valid children. anything else is failure or violation." 2026-09-26 04:23: "[...] But definitely get to the bottom of thei PageChildSource thing. tables should only activate with tables. Pages should make up it's mind as the parent" 2026-09-26 12:42: ""fallback" is concerning language. there should be no fallbacks. The page parent is making a choice. that's it. if it chooses table too much that's also just because it doesn't have the info it needs to make that choice. [...]" 2026-09-28 13:55: "since you are at it, can you add the same type of Jev info to the page parent about likelihood of tables, chunks, etc.., having the different bits of info we want? This way the prompt can be used to decide if the information is (1) available all in one chunk (2) too scattered across chunks and we should use the more holistic workflow or (3) if tables are valuable or not (probably biggest savings)"
- What the run or review showed: owner's prompt 2026-09-26 13:48: "can you delve a bit more deeply to make sure the issues we were concerned about are gone and that page is steering well. is it calling all tables or whatever again?"
- Before:
```
class PageChildSource:
    """Open source-table Episodes, then lexical probes over prose text."""
        if self._next_source_table < len(self._source_table_regions):
            region = self._source_table_regions[self._next_source_table]
            self._next_source_table += 1
            return self._make_source_table(region)
        [...]
                proposal = await self._propose(
                    outline=self._state.outline,
                    previous_probes=tuple(self._state.probe_history),
```
- After:
```
PAGE EPISODE GOAL:
CURRENT GOAL STATE:
PAGE SUMMARY PREPARED WHEN THIS EPISODE OPENED:
JEV ASSESSMENTS OF UNPROCESSED TABLES AND PROSE CHUNKS:
VALID CHILDREN ON THIS PULL:
PREVIOUS CHILDREN AND THEIR MEASURED RESULTS:
Choose exactly one option_id from VALID CHILDREN. [...]
Option IDs shown only in PREVIOUS CHILDREN have already been consumed and are
not available. [...]
A source_table option exists only for a table region actually detected in this
page. Use that region's Jev probabilities to judge whether the table is likely
to contain the requested kinds of information. Do not manufacture a table
```
- The page parent no longer opens every table first; a model picks one child from those that physically exist, shown the Goal, a prepared page summary, Jev probabilities per table and chunk, and what earlier children yielded.

### 2026-09-29 dc1718d question_pipeline/episode_binding/run_binding.py
- Which message: down (what the root uses to open each strategy, and what a strategy is handed).
- Trigger: commit message: "Make root strategy selection iterative" (no body). New comment: "The root source proposes the first strategy exactly as it proposes every later one: from the current Goal and an initially empty strategy history. There is no separately generated seed strategy." Prompt not identified.
- What the run or review showed: not recorded.
- Before:
```
-    4. a declared family eligible to open -> build it. **No model call.**
-    5. otherwise sample.
-        for family in self._declared():
-            instance = self._instances.get(family, 0)
-            return self._open(
# pipeline.py: seed strategy from strategy.initial_queries(self.llm, cfg.question, ...)
-                    expansion_op="llm_initial",
# strategy_binding.py:
-        task = self._next_task(self._family)
```
- After:
```
+    4. sample one next strategy from the completed strategy updates and current
+       Goal deficits.
+        terminal state, provider health, page budget, completed strategy
+        updates, and declared target ids. [...]
+    """One strategy Episode's private sequence of proposed searches."""
+        task = self._next_task(self._strategy_key)
+                    metadata={
+                        "strategy_key": str(strategy_key),
+                        "strategy_operator": str(family),
```
- Every strategy, the first included, is now proposed from the Goal and the completed strategies' updates, and a strategy runs only its own proposed searches rather than the shared queue for its family.

### 2026-09-30 546526a method_loop/episode.py
- Which message: up (child to parent).
- Trigger: commit message: "Separate child results from episode completion" (no body). New docstrings: "``result`` and ``completion`` remain separate. A child can therefore return accepted results and also report that its source later failed or a bound cut it short." and "Status controls estimator eligibility; it never erases accepted result identities produced before a later failure or bound cut." Invariant check added: "only method_loop may construct EpisodeUpdate; return EpisodeResult from the binding". Prompt not identified.
- What the run or review showed: not recorded.
- Before:
```
    to_parent: Optional[Callable[[EpisodeRecord], EpisodeUpdate]] = None
        update = self.to_parent(record)
# provider_binding.py:
-    if record.ended_by not in (END_EXHAUSTED, END_YIELD_STOP):
-        return IncidenceObservation.excluded(
-            f"child ended {record.ended_by}{reason}; its trace is retained but "
-            "it does not enter the parent's controller"
# rarefaction.py:
-                "failed and excluded observations cannot carry incidence data"
```
- After:
```
class EpisodeUpdate:
    """The method-owned compact message from one child to its parent.
    record_id: str
    goal: EpisodeGoal
    result: Any
    completion: EpisodeCompletion      # ended_by, end_reason, units_consumed
    controller_input: Any
    prompt_context: Any = None
    to_parent: Optional[Callable[[EpisodeRecord], EpisodeResult]] = None
    parent_controller_input: Optional[Callable[[Any, EpisodeCompletion], Any]] = None
```
- The parent receives a child's accepted results and how the child ended as two separate fields, results of a child cut short are no longer erased, and the method, not the binding, assembles the update.

### 2026-10-14 a7700e9 question_pipeline/episode_binding/chunk_binding.py
- Which message: up (what a failed model call becomes in the parent's record of units).
- Trigger: commit message: "Interrupt runs on terminal provider failures and bound Jev requests" (no body). `docs/NEXT_STEP.md`: "Failed model work cannot become a skipped Page or a completed observation through ordinary exception handling". Prompt not identified.
- What the run or review showed: `docs/NEXT_STEP.md`: "Independent review was dispatched serially to `/root/model_failure_stop_orchestrator/review_terminal_model_failure`. Its first verdict was: **"BLOCKING — two required-model failures can still become ordinary failed acquisition units."** Final table-extraction validation and the chunk-owned extraction deadline could still return failed `PageMaterial`."
- Before:
```
-        except Exception as exc:  # noqa: BLE001 - one chunk is one failed unit
-            error_class = classify_error(exc)
-            chunk_record.update(
-                {
-                    "failed": True,
-                    "failure_class": error_class or type(exc).__name__,
-            return PageMaterial(
-                fate=page_fate(
-                    extraction=EXTRACT_RAISED,
```
- After:
```
+                result = await extract_required_chunk(
+                    extractor,
+                    str(unit.span.text),
+                    timeout=self.extraction_timeout_sec,
+                )
```
- A chunk whose required model call fails no longer reaches the parent as a failed unit; the failure stops the run and nothing is reported upward for it.

## Other kinds of edit seen

- Prompt payload clipped mid-structure replaced by whole-element reduction or windowing (besides 0ea31fd): 2 (a5399f2 planner and count-evidence judge, 9534fca best-guess evidence).
- A number the model was asked to synthesize from a clipped prompt replaced by a number computed in code, with the model call deleted: 1 (7ca0d8c, Chao1 count expectations).
- Documentation restating when and to whom a child's result passes, ahead of a code change: 2 (b72a597, answering the 2026-09-09 08:07 prompt; 5cf2208).
- Jev measurement requests for the search and page parents resized, recorded whole, or no longer silently split on a token-limit rejection: 3 (24b284c, 56ef8ee, 60a167f).
- Selection history, Jev assessments and prior page outcomes persisted so a continued run does not reassess or reorder what a parent was told: 2 (dcbd661, 53de0a8 continuation text).
- Re-ask that shows the model its invalid page-child choice and the currently valid children: 1 (53de0a8).
- Context handed to the controller's threshold adapter (report, recent realized credit window, last productive baseline): 1 (53de0a8).
- GASL planner shown the artifacts earlier steps produced: 1 (0c37009, 2026-05-18, before the Episode loop).
- Message builders moved between modules with no change visible in the commit title to what they hold: 4 (6e01d40 split of acquisition.py, d8ebc8c, a0135fd, 74c66f5).
