# Message edit cases in episodic_workflow and orbital_workflow

Cases mined by reading the two repositories' history and documents (read-only git
and file reads; no code run). The owner's prompts are quoted from
`docs/openchia/episode_message_passing_sources.md`. Codex session
`01a11e7c-362d-7703-93a9-3acbdef9917a` has working folder
`/home/chia/repos/episodic_workflow`; session `01a13aad-5417-7f72-81e1-db6fc3cf8cfd`
mentions episodic_workflow and not orbital_workflow; session
`01a14777-9de3-72e2-afad-4e11918a8a02` mentions orbital_workflow mostly. A prompt is
quoted as a trigger only when its date, time and subject sit directly before the
commit that made the edit.

episodic_workflow's first commit (`16538f3`, 2026-10-09) squashes all earlier
work. For edits made before it, the "before" comes from the run study
(`docs/RESPONSE_FAILURE_STUDY.md`), not from git.

Message kinds: down = parent to child; go to go = from one go of an Episode to its
next (what its own prompt shows); up = child to parent.

### episodic_workflow 2026-10-09 16538f3 case_reports/research/engine.py
- Which message: down.
- Trigger: commit message: "Add standalone episodic workflow (work in progress)" (gives no reason). `docs/RESPONSE_FAILURE_STUDY.md`, "Parent Contract Follow-Up": "The V2 root selected specific target subjects, but the investigation created new dependency-template subjects instead. Inspection found a real delivery gap". Prompt not identified.
- What the run showed: "`EpisodeRequest` retained the parent's reporting contract, while model inputs during child work omitted it. The message also listed every known scenario, rather than the root's selected subjects."
- Before (shape, from the study):
  ```
  EpisodeRequest retained the parent's reporting contract,
  while model inputs during child work omitted it.
  The message also listed every known scenario
  ```
- After (`context()` in engine.py at 16538f3):
  ```python
  def context(self):
      return {**self.run.context, "defined_scenarios": dict(self.ledger.scenarios),
              "requested_subjects": list(self.requested_subjects),
              ...
              "parent_information_contract": self.parent_contract.as_record() if self.parent_contract else None}
  ```
  Study: "The current binding now exposes the actual contract and selected subjects throughout the child branch, including extraction and mandatory reasonableness review."
- What changed: every model call inside the child branch now gets the parent's contract and only the root's selected subjects.

### episodic_workflow 2026-10-09 16538f3 case_reports/research/engine.py (`synthesize`)
- Which message: up (and the parent's next proposal context).
- Trigger: commit message: "Add standalone episodic workflow (work in progress)". Study, "Follow-Up: Approved Tree V3 / Control and Communication Findings": "The audit retains full records, but passing those records repeatedly into proposal contexts is not condensed communication." Prompt not identified.
- What the run showed: "Parent-facing requests also remained large despite diagnostic compaction. The largest serialized request was 1,310,558 characters: evidence options contributed 531,979, child reports 540,217, and accumulated findings 92,229."
- Before (shape): child reports carried the evidence bodies themselves; the study calls them "repeated evidence bodies" and "passing those records repeatedly into proposal contexts".
- After (end of `synthesize` at 16538f3):
  ```python
  return {**report, "changes": {
      "evidence_index": evidence_inventory(changes["evidence"], changes["qualitative_evidence"]),
      "assumptions": changes["assumptions"],
      "interpretation": "Change index only. The parent retains all admitted records separately; counts are not scientific credit."}}
  ```
  Study: "Child reports carry a change index and only issues/diagnostics not already held by the invoking parent." "An offline re-projection of V3's largest request reduced its serialized size from 1,310,558 to 836,570 characters (36.2%)".
- What changed: the parent gets an index of what changed in the child and only diagnostics it does not already hold, not the evidence records.

### episodic_workflow 2026-10-09 16538f3 case_reports/research/report.py, workflow.py
- Which message: go to go (the root's own proposal input).
- Trigger: commit message: "Add standalone episodic workflow (work in progress)". Study, "Follow-Up: Approved Tree V5 / Scientific Parent Feedback". Prompt not identified.
- What the run showed: "V5's parent repeatedly investigated equation fidelity while no target numerical parameterization existed."
- Before (shape, from the study): "The parent received a yield score, the metric catalog, evidence and earlier findings, but lacked a compact view of current requested conclusions."
- After (`scientific_progress` in report.py, passed in `propose`):
  ```python
  targets[subject] = {
      "coverage": scenario["coverage"],
      "complete_parameterization_available": scenario["complete_parameterization_available"],
      "assessed_numeric_fields": sorted({a["field"] for a in active if a["value"] is not None}),
      "assessed_condition_fields": sorted({a["field"] for a in active if a["value"] is None}),
      "evaluated_parameterizations": len(scenario["alternatives"]),
  }
  return {"targets": targets, "requested_quantities_per_target": list(metrics),
          "calculated_quantities": sum(row["status"] == "calculated" ...),
  ```
  Study, V6 (next run): "The new scientific-progress view was present in every root choice after the first, showing zero calculated quantities and no assessed numerical inputs. That feedback alone did not redirect the parent's repeated equation investigations."
- What changed: each root go now shows, per target, which outputs and inputs are covered, the same view the closing report uses.

### episodic_workflow 2026-10-14 ba04aaa case_reports/research/admission.py, engine.py
- Which message: up.
- Trigger: commit message: "Add scenario-aware target credit and Codex provider options" (gives no reason for this edit). Study, "V8 Search-to-Parent Audit": "Inspection of the existing model-attempt and source records changed the diagnosis: relevant information was found and even extracted, but failed to become usable retained evidence." Study also records: "The user's mouth-area and entrainment examples were a reason to inspect the workflow". Prompt not identified.
- What the run showed: "Call 213 received empty evidence changes/findings and an operational-limit diagnostic at `chunk:67271:71248`. Its summary said no snippets or source-location rankings had been added." "The return distinguished operational failure from scientific disproof, but did not convey that a relevant passage and concrete candidate evidence had actually been found. The parent could not distinguish this from an unsuccessful search."
- Before (`failure_result` in engine.py):
  ```python
  return ResearchResult(issues=(issue,), evaluated=False, diagnostics=({
      "stage": stage, **self.run.model_diagnostic(exc),
      "proposal": diagnostic_value(self.last_proposal)},))
  ```
- After (admission.py and engine.py at ba04aaa):
  ```python
  exc.extraction_state = {
      "status": "independent_review_incomplete", "source": request["source"],
      "source_version": source_version, "candidate_count": len(candidates), "candidates": index,
      "checks_completed": "Exact source-span match; declared fields; numeric representation, conversion and domain checks where applicable",
      "not_established": "Independent verification of meaning, units, entailment and applicability; these candidates are not admitted evidence or a completed rejection",
  }
  ...
      "requested_fields": list(self.focus),
      **({"extraction_state": exc.extraction_state, ...} if hasattr(exc, "extraction_state") else {})},))
  ```
- What changed: when review could not finish, the failure record carried up names what was extracted, where in the source, and that it was still unreviewed.

### episodic_workflow 2026-10-14 ba04aaa case_reports/research/acquisition.py
- Which message: down (strategy to its search child; the query string).
- Trigger: commit message: "Add scenario-aware target credit and Codex provider options". Study, "V8: Contract Progress and Remaining Steering Problem". Prompt not identified.
- What the run showed: "Query proposals at calls 386, 394 and 407 contain multi-action instructions to retrieve particular pages, inspect XML, follow links and extract equations. `SearchSource` forwards that string to `providers.search(query, limit)`, and the configured adapter sends it as the literal web-search payload. Those instructions were not executed as a browsing program."
- Before:
  ```python
  instruction="Propose a search within this evidence approach using prior source findings and failures. Do not stop; numerical yield controls continuation. Do not repeat an identical query.",
  ...
  "query": {"type": "string", "minLength": 1, "description": "New concrete search query"},
  "objective": {"type": "string", "minLength": 1, "description": "Information this search should resolve"},
  ```
- After:
  ```python
  search_execution={
      "query": "Passed unchanged to a web search provider as a literal search-engine query.",
      "result": "Source candidates, not execution of a browsing plan. The search episode selects sources; page and reading episodes retrieve and examine their content.",
  },
  ... "The query field is search text, not instructions to an agent. Use searchable terms, identifiers, "
  "phrases or a concise search question. Instructions to open URLs, inspect XML, follow links, "
  "extract equations or stop are not executed by the search provider. Put the information need "
  "and interpretation requirements in objective, separate from the literal query. ..."
  ```
- What changed: the child's literal query field and the information need it serves are separated, and the proposer is told what the query field will be used for.

### episodic_workflow 2026-10-14 ba04aaa case_reports/research/communication.py, engine.py
- Which message: up.
- Trigger: commit message: "Add scenario-aware target credit and Codex provider options". Study, "V10 / Behavior And Communication Gaps", item 2: "Return synthesis preserved uncertainty but not the decisive reading boundary." Prompt not identified as the trigger. The prompt of 2026-10-09 21:30 (codex, 01a11e7c) pastes the study's text, including: "Parents need actual reading coverage, distinguishing “not examined” from “examined but uninformative.”"
- What the run showed: "Later parents repeatedly received that exact equations were not recovered. They did not receive a compact, dependable distinction between retrieved-but-unexamined text and examined text that failed to answer the question." "The PNAS HTML was examined only through character 8,819 on three separate invocations."
- Before (`synthesize` changes at 16538f3, no reading record):
  ```python
  changes = {
      "evidence": [...],
      "qualitative_evidence": [...],
      "assumptions": [...],
  }
  ```
- After (ba04aaa):
  ```python
  "reading_coverage": reading_coverage(a for a in result.reading_attempts
      if identity(a) not in self.ledger.reading_attempts),
  ...
  group["interpretation"] = (
      "Half-open character offsets in this source version. Examined means supplied to an extraction attempt; "
      "reviewed means extraction/admission completed, not that every claim was accepted or the question resolved. "
      "Different questions may need rereading. Unexamined text cannot support an absence claim.")
  ```
  Synthesis instruction: "Distinguish unexamined material from examined but uninformative material."
- What changed: the child's return is built from examined, reviewed and unexamined ranges per source version, so the parent can tell unread text from text read without result.

### episodic_workflow 2026-10-14 ba04aaa case_reports/research/modeling.py
- Which message: down (calculation proposal to its reviewing model call).
- Trigger: commit message: "Add scenario-aware target credit and Codex provider options". Study, "V14 / Remaining Contract Problems", item 1. Prompt not identified.
- What the run showed: "At calls 229 and 231 the reviewer claimed susceptible count was omitted; call 229 also claimed risk tolerance was omitted. Both fields were present in the review request's resolved `facts` and in the actual calculation inputs. ... The request includes opaque proposal references and a separate resolved list; a compact explicit binding view should make input presence distinguishable from scientific applicability."
- Before (16538f3):
  ```python
  review = agent({
      "operation": "review_research_model", "proposal": action,
      "facts": [f.semantic_record() for f in facts], "context": context,
      "instruction": (
          "Check scientific compatibility independently. ...
  ```
- After (ba04aaa):
  ```python
  bindings = {fact.field: {"option_reference": reference,
                          **{k: v for k, v in fact.semantic_record().items()
                             if k in {"subject", "value", "unit", "kind"}}}
              for reference, fact in zip(references, facts)}
  ...
      "resolved_numeric_inputs": bindings,
      "selected_condition_statements": action.get("conditions", {}),
      "instruction": (
          "resolved_numeric_inputs maps the actual selected references to their canonical fields, "
          "values, units and subjects. Use this binding to establish which inputs are present; "
          "do not infer missing fields from opaque reference names or their order. ..."
  ```
  Study, V15: "The false missing-susceptible-count and risk-tolerance judgments from V14 did not recur."
- What changed: the reviewer receives each selected input keyed by its field name instead of opaque references beside a separate list.

### episodic_workflow 2026-10-14 ba04aaa case_reports/research/acquisition.py (`ReadingSource`)
- Which message: down (reading Episode to its extraction call).
- Trigger: commit message: "Add scenario-aware target credit and Codex provider options". Study, "V20 Live Finding: Composite Text Was Not Quotable Source Text": "The request itself caused this mismatch". Code comment added: "Joining nonadjacent rows creates text that cannot be quoted as one original span. Present the actual spans instead." Prompt not identified.
- What the run showed: "Calls 283, 291 and 305 returned valid JSON describing an insufficiently labeled table ... However, each quoted the same composite of the displayed header and rows, with inserted blank lines. Admission rejected that composite because no individual original span contained it." "`ReadingSource.read` passed a newline join of selected spans as `source_text`, even when a table header and its rows were nonadjacent in the original document. Original spans were also provided, but the synthesized display looked like quotable source text."
- Before (16538f3):
  ```python
  result = extract_and_admit(agent, text="\n".join(s.text for s in spans),
      source=self.document.source, focus=self.focus, ...
  # admission.py request:
  "canonical_units": UNITS, "model_conditions": CONDITIONS, "source": source, "source_text": text,
  ```
- After (ba04aaa):
  ```python
  if request["operation"] == "extract_research_evidence":
      # Joining nonadjacent rows creates text that cannot be quoted
      # as one original span. Present the actual spans instead.
      request = {k: v for k, v in request.items() if k != "source_text"}
      ...
      "source_spans": {k: s.as_record() for k, s in allowed.items()},
  ```
- What changed: the extracting model no longer sees a joined display of spans, only the original addressable spans.

### episodic_workflow 2026-10-14 ba04aaa case_reports/research/engine.py, docs/RESEARCH_EPISODES.md
- Which message: down and up.
- Trigger: commit message: "Add scenario-aware target credit and Codex provider options". Owner's prompt, 2026-10-13 21:02 (codex, 01a11e7c-362d-7703-93a9-3acbdef9917a): "Children can NEVER inherit the parent's entire field list. we established that in OpenChia, which you have access to and can see the design principles there in the episode refiner. NEVER. NEVER NEVER. FUCKWAD. All CHILD SYNTHESES UP TO PARENT ARE ONLY VERY LITTLE INFO ON TRENDS PARENT CAN USE TO STEER."
- What the run showed: study, V19 call 49 (same commit): "a page-level retained summary reproduced a sensitivity table's numerical grid and repeated global target-model warnings, although the invoking page's goal was source-specific outbreak evidence." Study, V18 (same commit) had changed focus to "explicit rather than silently defaulting to the entire parent field list."
- Before (down, RESEARCH_EPISODES.md): "An investigation may give a strategy its own evidence focus, including an intermediate quantity needed to resolve the parent's uncertainty." Extraction request: `"question": question, "focus": list(focus), "context": context,`
  Before (up, `synthesize` at 16538f3):
  ```python
  report = {"findings": [...], "changes": changes,
            "unresolved": [v for v in result.issues if v not in self.ledger.issues],
            "diagnostics": condensed_diagnostics(...),
            "completion": {**completion.as_record(), "reason": result.stop_reason,
                           "resources": self.run.sources[request.goal.goal_id].resource_usage()}}
  ... "required": ["findings", "uncertainties"], "properties": {
      "findings": {"type": "array", "items": {"type": "string"}, ...
  ```
- After (down, RESEARCH_EPISODES.md): "There is no model-selected `focus` field list or inherited parent checklist. The parent supplies a specific question and necessary context in its objective." "Children do not copy parent findings, uncertainties, diagnostics, the root's full scenario set or its model catalog into their reasoning prompts."
  After (up, `synthesize` at ba04aaa):
  ```python
  "Return one brief paragraph answering the parent's reporting contract. "
  "Synthesize trends and consequential changes in understanding that help the parent "
  "choose its next action. ... Do not reproduce facts, tables, "
  "field lists, provenance indexes, audit identifiers, reading offsets, raw errors or the child's history. "
  ... "Your only return field is findings."),
  "response_contract": {... "required": ["findings"], "properties": {
      "findings": {"type": "string", "minLength": 1, ...
  ```
- What changed: the child stops receiving a field list from its parent, and the parent receives one short paragraph instead of lists, change records, diagnostics and completion data.

### episodic_workflow 2026-10-15 1ffb676 case_reports/research/engine.py
- Which message: go to go (each Episode's own decision input).
- Trigger: commit message: "Fix reused calculation lineage and remove passive issues lists". Code comment added in communication.py: "A completed scientific judgment, including unsupported or contradicted, is reported on its claim. It is not an unsuccessful operation." Prompt not identified.
- What the run showed: not recorded in the repository.
- Before:
  ```python
  self.decision_summary = {"findings": [], "uncertainties": [], "failures": []}
  ...
  "own_unresolved": communication["uncertainties"],
  "failure_implications": communication["failures"],
  ...
  issue = f"{stage} failed: {type(exc).__name__}: {exc}"
  return ResearchResult(issues=(issue,), evaluated=False, diagnostics=({
  # tools.py:
  issues.append(f"Parameter {fact.field} has no completed reasonableness assessment")
  ```
- After:
  ```python
  self.decision_summary = {"findings": []}
  ...
  return ResearchResult(evaluated=False, diagnostics=({
      "stage": stage, "status": "failed", **self.run.model_diagnostic(exc),
  # tools.py:
  complete = False
  ```
- What changed: the Episode's next prompt no longer carries accumulated issue sentences, unresolved lists and failure-implication lists; failures carry a status field instead.

### episodic_workflow 2026-10-16 1d18bda case_reports/research/engine.py (`parent_report`)
- Which message: up.
- Trigger: commit message: "Keep parent communication structured and record source-input corrections." Owner's prompts (codex, 01a13aad-5417-7f72-81e1-db6fc3cf8cfd):
  - 2026-10-15 17:12: "so was the copy of the identifier put in by an LLM call or put in by a deterministic function? for the most part, we have tried to make these communicationsn to the parent episode as determistic as possible. That usually means supplying a formal json of terms with definitions to fill out that helps the LLM summarize. Is this the pattern we are following or not? confirm yes or no"
  - 2026-10-15 17:14: "The LLM is not deterministic code btw. You just said it was created and returned by deterministic code. Make these statements more precisely. Returned here means returned to the parent. Not just returned in general to somewhere else."
  - 2026-10-15 17:16: "There should be no findings paragraph returned to the parent. THE JSON IS WHAT IS RETURNED TO THE PARENT. That's how we keep control of the information and prevent prompt injections. WE DO NOT ALLOW AN LLM TO COMMUNICATE WITH THE PARENT DIRECTLY."
  - 2026-10-15 17:19: "so don't do that. like that seems pretty simple. i have two more parts i need you to hunt down. what did you mean when you said there was an LLM call after that that communicates or summarizes a paragraph for the parent"
  - 2026-10-15 17:21: "Figure out exactly what fields of info to synthesize to pass to parent to make the next decision. DO NOT ALLOW VAGUE INSTRUCTinoS LIKE SUMMARIES"
  - 2026-10-15 17:27: "Send a subagent to look for any other violations of this shape. i.e,. the freeform paragraph parent return"
- What the run showed: not recorded in the repository.
- Before (`synthesize`, ba04aaa to 1ffb676):
  ```python
  report = self.run.complete({
      "operation": "synthesize_research_findings",
      "parent_contract": request.report_contract.as_record(),
      "child_objective": str(request.goal.objective),
      "changes": changes, "completion_reason": result.stop_reason,
      "instruction": (
          "Return one brief paragraph answering the parent's reporting contract. ...
      "response_contract": {... "required": ["findings"], ...
  ```
- After (`parent_report`, docstring "Project existing validated work records into a closed parent JSON return."):
  ```python
  parameters.append({**subject_refs(fact.subject), "parameter": fact.field,
      "value_state": "numeric_value_returned", "value": number(fact.value),
      "unit": unit(fact.field, fact.unit),
      "origin": enum(fact.kind, {"source_observation", "source_model_parameter", "derived", ...}),
      "relevance": relevance(fact.subject, fact.field, fact.key)})
  ```
  RESEARCH_EPISODES.md: fields `parameter_results`, `reviews`, `calculations`, `reading_coverage`, `operations`, `completion`. "Existing work-call JSON and runtime records supply these fields. No second summary call, findings paragraph, direct child prose message, raw diagnostic text or free-form completion reason is returned."
- What changed: the parent receives fixed JSON fields copied by code from recorded work, and no model writes anything that reaches the parent.

### episodic_workflow 2026-10-16 1d18bda case_reports/research/communication.py, workflow.py
- Which message: go to go (recorded in the Episode's own action JSON; RESEARCH_EPISODES.md: "not added to the child's upward return contract").
- Trigger: commit message: "record calculation deferrals in the existing action JSON." Owner's prompts (codex, 01a13aad-5417-7f72-81e1-db6fc3cf8cfd):
  - 2026-10-16 08:40: "though for reasons of this platform i would like it see why the parent didn't decide to run and gain credit"
  - 2026-10-16 08:42: "it should be returned as information to the parent and/or to the main table status"
- What the run showed: not recorded in the repository.
- Before (`proposal_schema`, 1ffb676): properties `action`, `objective`, `parameter`, `deliverable`, `subjects`, `scenarios`, `subject`, `source_inputs`, `conditions`, `basis`, `parameterization`, `metrics`, `operator`, `prediction`, `observation`, `metric`. No field for why a calculation was not chosen.
- After:
  ```python
  reasons = {
      "missing_value": "A numeric input needs a value before the intended calculation.",
      "input_error": "A selected input may record the wrong quantity, value, unit or source; ...",
      "unresolved_condition": "A physical model condition needs to be stated or resolved for the intended calculation.",
      "model_constraint": "The intended calculation has a model or parameter constraint that the chosen work addresses.",
      "improving_evidence_support": "The chosen work aims to strengthen evidence or model support instead of performing this calculation now.",
  }
  item_fields = {"subject", "field", "reason", "related_fields", "route_ref", "error_refs"}
  ```
  Root instruction: "For investigate, include calculation_deferrals identifying one or more requested-output rows affected by this choice, using the defined reason codes and current table references. ... This records your decision; it does not change readiness or credit."
- What changed: when an Episode chooses to investigate instead of calculate, its action now names the affected output rows and a coded reason.

### orbital_workflow 2026-10-17 78c1f76 orbital_workflow/communication.py
- Which message: up (form declared by the parent going down).
- Trigger: commit message: "Build episodic orbital search with durable storage and run visualization" (gives no reason for this edit). COMMUNICATION.md: "The generic source contract checks exact fields and audit identities; that alone does not prohibit prose values. This project adds recursive typed-schema checks to enforce the orbital return boundary". Owner's prompts (codex, 01a14777-9de3-72e2-afad-4e11918a8a02):
  - 2026-10-16 23:25: "how is the report composed to the parent. reports must be defined json fields - not paragraphs, not free text inside of json. it must represent useful information and trends from the child episode that the parent can use to steer it's next decision."
  - 2026-10-16 23:29: "the parent should supply the info it wants back, but it must be structured in certain ways. does that make sense? so if the parent is encouraging free-form, it needs to stop. your fields still do not stop free form. they are still too open except as maybe an example template for the parent to try to use, but even then you need to give some exact examples."
- What the run showed: not recorded before the change. COMMUNICATION.md: "The earlier all-string reports are not migrated, silently accepted, or presented as evidence that this new boundary was used."
- Before (generic contract copied from episodic_workflow `method_loop/communication.py`):
  ```python
  decision: str
  measurements: Mapping[str, Any]
  information: Mapping[str, str]
  ```
  ReportContract docstring: "``information`` maps each required return field to its decision-relevant meaning."
- After:
  ```python
  def report_contract(decision, measurements, fields):
      """Compile parent-selected fields; legacy all-string contracts cannot pass."""
      ...
          if not isinstance(field, Mapping) or set(field) != {"name", "meaning", "schema_json"}:
              raise ReportBoundaryError("Every requested field requires name, meaning and schema_json")
  ```
  Example the parent is shown: `{"name": "trend", ... "schema_json": "{\"type\": \"string\", \"enum\": [\"increasing\", \"decreasing\", \"nonmonotonic\", \"undetermined\"]}"}`. "An unrestricted `{"type":"string"}` or open `{"type":"object"}` cannot serve as a return type."
- What changed: the parent must declare a closed JSON type for every field it asks for, so the child's return cannot hold free text.

### orbital_workflow 2026-10-18 0f6f8fb orbital_workflow/scientific.py, tools.py
- Which message: go to go (the comparison result in the Episode's own next decision input).
- Trigger: commit message: "project comparison references to local run indices while retaining the typed-report identity guard." GOAL.md: "The audit guard correctly blocked that model input." Prompt not identified.
- What the run showed: GOAL.md: "Run005 exercised simulation, simparts and arithmetic, then stopped with a boundary error: its parent-owned comparison exposed a saved artifact reference also held by a closed child."
- Before:
  ```python
  "sim.compare": "JSON {left:{...sim.run fields...},right:{...sim.run fields...}}. Two explicit matched observations. ..."
  ...
  return Observation("sim.compare", compare(left, right, self.persistence_settings),
                     tuple(dict.fromkeys((*left_refs, *right_refs))))
  ```
- After:
  ```python
  references = measurements.pop("observation_references")
  measurements["run_indices"] = {side: [index + 1 for index, ref in enumerate(runs)
                                        if ref == references[side]]
                                 for side in ("left", "right")}
  ...
  findings = ({"operation": observation.operation, "run_index": len(runs),
               "measurements": plain(observation.findings)},)
  ```
  COMMUNICATION.md: "Raw references remain in immutable tool results and machine evidence. The audit-identity guard stays intact".
- What changed: the Episode sees its own local run numbers for compared runs instead of stored artifact references.

### orbital_workflow 2026-10-18 29f5cda orbital_workflow/scientific.py
- Which message: go to go (the planner's next proposal after a malformed one).
- Trigger: commit message: "Return only attributed, typed parser feedback before acquisition and ask the planner for a well-formed action through the unchanged report guard." Code comment: "No Acquirable exists yet. Preserve the original cached response; request another proposal instead of evaluating or repairing it." Prompt not identified.
- What the run showed: METHOD_AUDIT.md: "Run006 saved 549 acquired units, then its planner placed an unevaluated arithmetic expression directly in a JSON numeric value for `math.arithmetic`. The outer structured response was cached, but decoding `arguments_json` raised before forming a tool action." GOAL.md: "then stopped with a planning JSON error."
- Before:
  ```python
  args = json.loads(response["arguments_json"])
  ...
  response = await binding.models.complete("decide-" + identity(list(view.path)),
      binding.settings["models"]["routing"]["decide"], INSTRUCTIONS, context, ACTION_SCHEMA)
  if response["action"] == "tool":
      return binding.tool(response, kind=self.kind, request=self.request)
  ```
- After:
  ```python
  own_inputs = {**declared_inputs, **({"action_request_diagnostic": diagnostic}
                                    if diagnostic is not None else {})}
  ...
  return {"code": "invalid_json", "category": details["category"],
          "field": field, "index": index,
          "line": details.get("line"), "column": details.get("column"),
          "position": details.get("position"), "proposal_index": proposal_index}
  ```
  INSTRUCTIONS: "If action_request_diagnostic is supplied, propose a new well-formed action using its field and parser location. That earlier proposal was not executed and created no acquisition, score or controller turn."
- What changed: a malformed proposal no longer stops the run; the planner's next prompt names the field and parser position that failed.

### orbital_workflow 2026-10-19 bceae35 orbital_workflow/scientific.py (`synthesize`)
- Which message: up.
- Trigger: commit message: "preserve inherited credit and parent-owned forms". Audit A3-Q1 records the owner's principle 20: "Use the existing work call to gather required information. Do not add a separate freeform summarization call." BRIEF.md quotes the owner: "Actual progress, recorded state, communication to the responsible episode, and credit assignment must describe the same work." Owner's prompt, 2026-10-18 20:18 (codex, 01a14777-9de3-72e2-afad-4e11918a8a02): "DO YOU UNDERSTAND THE METHOD_LOOP and that communications are controlled (deterministic is your word and is kind of wrong). Child episodes report to parents using a form."
- What the review showed: A3-F2: "SIM8 swaps the first two candidate velocity associations and reports several nonzero vx runs as vx=0 ... Its best score belongs to vx=0.05, but best_observed_velocity says vx=0. SIM17 reports best_local_score=8.793796938194116e-67 at [0.2,-1.202], although its own correctly copied row has 5.691136865141231e-25 at [0.199,-1.201], the actual maximum among its ten runs. The higher value and velocity were present in the composer input." A3-Q1: "Every completed scientific child enters ScientificBindings.child.synthesize, which launches a fresh report-* FAST completion after all child acquisitions".
- Before:
  ```python
  async def synthesize(result, completion, request):
      schema = generation_schema(contract.value_schema)
      report_id = "report-" + identity({"parent": list(view.path), "unit": view.units_consumed})
      try:
          report = await self.models.complete(report_id,
              self.settings["models"]["routing"]["synthesize_report"],
              "Compose the parent's requested typed report from supplied observations. ...",
              {"objective": ..., "task_context": ..., "assignment": ...,
               "contract": contract.as_record(), "completion": completion.as_record(),
               "observations": plain(result.findings)}, schema)
  ```
- After:
  ```python
  def synthesize(result, completion, request):
      if not isinstance(result, ReportedEvidence) or result.report_values is None:
          raise ReportBoundaryError("The child must return its completed parent form")
      values = plain(result.report_values)
      validate_report(values, request.report_contract.value_schema)
      return values
  ```
  COMMUNICATION.md: "Explicit recorded bindings copy requested facts from the exact saved scored observation. Remaining interpretation fields are filled by the child in a final REASONING turn in its existing decision conversation, after its last acquired result. Recorded-only forms need no final model call. There is no independent FAST composer."
- What changed: factual fields in the parent's form are copied by code from saved observations, and the rest are filled by the child itself in its own conversation, not by a separate model call.

### orbital_workflow 2026-10-19 bceae35 orbital_workflow/scientific.py (INSTRUCTIONS)
- Which message: down (what the parent asks for when it commissions).
- Trigger: commit message: "Bind fixed physics to scenarios, preserve inherited credit and parent-owned forms". Audit A2-F03 cites the owner's invariant: "Actual progress, recorded state, communication to the responsible episode, and credit assignment must describe the same work." Prompt not identified.
- What the review showed: A2-F03: "Root receives a valid typed report with seven newly tested complete-model candidates (highest listed score4.865355521525441e-07), force outcomes and next direction. The report omits both0.3574559702785158 and [0,45]. Its next actual input contains controller.credit=0.3574559702785158 and that report. The next root response explicitly calls the score unassigned and commissions a provenance investigation, guessing force-variant mismatch."
- Before (INSTRUCTIONS at 29f5cda):
  ```
  See report_field_examples for exact typed field declarations. Choose the
  information needed for your next decision; the examples are not mandatory fields.
  Commission a smaller question with useful information to return; recursive simparts is allowed.
  ```
  Root inputs also held `"scenario": binding.problem` and `"suggested_initial_environment"`.
- After:
  ```
  Whenever a child can contribute to your score target, request its
  parent_target_best observation with velocity, score and requested/observed
  intervals, as shown in report_field_examples. This identifies the work supplying
  your numerical gain, including work from deeper descendants. You choose the
  field name and exact form before launch; no extra fields are injected afterward.
  Do not pass scenario physics, forcing trials, solver configuration or their
  ownership through child assignments or forms. The scenario host owns them.
  ```
- What changed: the parent is told to ask, before launch, for the observation that raised its score, and to leave scenario physics out of what it sends down.

## Other kinds of edit seen

- Failure feedback delivered to the Episode's own next choice, or naming the offending field or choice, instead of aborting or a vague message (V1 `option` diagnostics, V9 tool-specific choice errors, V14/V15 invalid references named, orbital 0f6f8fb `sim.request_diagnostic`, bceae35 `action_failure`, bceae35 format diagnostic for a malformed final form): 6.
- Prose response templates replaced by JSON Schemas for an Episode's own choice or a reviewer's reply (V1 first changes, V4 root schema, V5 strategy/page/review/synthesis contracts): 3.
- What the parent is told about capabilities and limits corrected (V6 scope contract, V12 derived-input prerequisites, V16 masked kernel misstated in synthesis, post-V16 metric constraints declared once): 4.
- Resource and call-cost information added to or removed from decision inputs (V3 remaining resources, V4 per-operation call costs, post-V16 removal of allowances and allocation guidance): 3.
- Failure record names the exact item that failed (V4 failed assessment names subject/field/value; ba04aaa failure record adds `requested_fields` and `question`): 2.
- Citations in parent-facing summaries narrowed to the cited basis (16538f3 assumption summaries; 92af787 `cited_assessment_evidence`): 2.
- Explanatory "meaning" strings in decision inputs rewritten after a mechanism changed (1ffb676 calculation_steps meaning; 7576c09 removed approval wording): 2.
- Credit policy exposed in decision input (1d18bda `credit_policy`): 1.
- Definitions or source units given to a reviewing or judging call (6578c49 parameter meanings for the sharing judge; reviewer receives printed value/unit and conversion factor): 2.
- Parent declares the kind of deliverable or the fields of each child's question (V18 `source_findings` versus `assumption_hypotheses`; V18 strategy/search/page parents choose fields): 2.
- Undeclared label passed downward found invalid (V18 `outbreak_calibration` in the root's focus): 1.
- Upward synthesis given the invoking parent's own objective and scope (V19 call 49; in the study only, superseded in the same commit): 1.
- Partial-judgment requirement split from scientific caveats (V20 `remaining_contract_needs` versus `limitations`; in the study only, not in committed code): 1.
- Scenario physics, forcing trials and solver settings taken out of assignments, tool arguments and forms, after audit A3-F1/A6-F01 found forcing-trial labels invented in reports (orbital bceae35): 1.
- Notation and escaping instruction added to synthesis (V3 backslash escapes): 1.
- Requested form checked against recorded source domains with typed `report_fields` feedback to the commissioning parent before launch (orbital bceae35): 1.
- Audit identities blocked from parent model inputs, with a named error (episodic 1d18bda `ParentModelInputError`): 1.
