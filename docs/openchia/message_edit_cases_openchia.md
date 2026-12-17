# Edits to Episode messages in OpenChia, with what triggered each

Mined from the history of this repository on all branches, outside `gpal/`, on
2026-12-07, with read-only git. Sources: commit messages and diffs, code
comments and docstrings, `docs/openchia/*.md` (including the owner's uncommitted
edits in the working tree), `docs/adr/`, and the owner's prompts compiled in
`docs/openchia/episode_message_passing_sources.md`. Commit times are local
(-0500); the prompt timestamps in the sources file match them. Everything inside
Trigger, Before and After is quoted word for word; "..." marks omitted lines.

The files and pages these cases name are as they stood at the commit cited.
Most of them were removed when OpenChia moved to the GPAL scheme
([ADR 0012](../adr/0012-openchia-follows-the-gpal-scheme.md)); read one with
`git show <commit>:<path>`. The cases are kept as evidence of what Episode
messages needed, not as a description of current code.

Directions: **down** = parent to child (assignment, what the child is told, the
form wanted back); **go to go** = what one iteration's prompt shows of earlier
iterations (history, rejection feedback); **up** = child to parent (report,
synthesis, return).

---

### 2026-09-30 44b782cae0 agent/episode_contract_models.py
- Which message: down (the commission a Creator Episode receives).
- Trigger: commit message: "feat(openchia): structure creator handoffs and runtime scope" (no body). Change report in the same commit: "Creator commissions no longer use a free-form instruction string." `docs/openchia/structured_creator_context.md`, added in the same commit: "Child Episodes receive the exact subset declared for their scope instead of a summary of the parent commission." and "The host performs no automatic prose-to-structure conversion because that would reintroduce the lossy summarization problem this channel removes." Prompt not identified.
- What the run or review showed: not recorded beyond "the lossy summarization problem this channel removes".
- Before:
  ```python
  class EpisodeCreatorContract:
      """Bounded instructions and host-owned evaluation for a creator Episode."""

      design_instructions: str
      design_scope: str
      assignable_capability_names: tuple[str, ...]
  ```
- After:
  ```python
  class EpisodeCreatorContext:
      """Lossless context manifest; summaries carry no authority in this channel."""
      entrypoint_artifact_id: OpaqueId
      artifact_references: tuple[EpisodeCreatorContextReference, ...]
  ...
  class EpisodeCreatorContract:
      """Structured context and host-owned evaluation for a Creator Episode."""
      design_context: EpisodeCreatorContext
      design_scope: str
  ```
  Each reference holds `artifact_id`, `content_hash`, `artifact_kind`, `schema_version`, `purpose`, `required`.
- The Creator gets references to whole structured documents that it must read, in place of one free-form instruction string.

### 2026-10-03 c000277bac iterative_episode_refiner/reports.py
- Which message: up (completed child reports in the parent's next input).
- Trigger: commit message: "feat(testing): checkpoint unified harness and Target Workflow terminology" (body does not mention reports). Docstring added: "Steering facts, not repeated full observations in every parent reply. The immutable report and shared scoped history retain the complete typed outcomes. Repeating their evidence payloads in child reports, preservation findings and current check state can overflow the worker protocol after one completed child. References preserve access without an LLM-written summary." Prompt not identified.
- What the run or review showed: `docs/openchia/unified_episode_test_harness_receipts.md`: "The new nested continuation test failed in its uninterrupted baseline: returning an attained Implementer to its Designer made the host reply exceed the default 1 MiB protocol limit. Thus this run proves no nested restoration. Parent context now uses a deterministic report overview with exact evidence references rather than embedding duplicated full observations; the full typed report remains in shared history. Verification of that correction is pending."
- Before (`runtime.py`):
  ```python
  "child_reports": [report.as_record() for report in child_reports],
  ```
- After:
  ```python
  "child_reports": [report_overview(report) for report in child_reports],
  ...
      return {
          "report_ref": record.ref.as_record(),
          "source_head_ref": body["complete_index_ref"],
          **{key: value for key, value in body.items()
             if key not in {"determinations", "preservation_findings", "complete_index_ref"}},
          "check_states": [{key: row[key] for key in (
              "requirement_key", "check_key", "purpose", "outcome", "observation_ref",
          )} for row in body["determinations"]],
          "preservation_check_keys": [row["check_key"] for row in body["preservation_findings"]],
          "details_query": {"refinement_collection": "reports"},
      }
  ```
- The parent stops getting each child's whole stored report and gets an overview of it in which full observations are replaced by references and check keys.

### 2026-10-03 7222da1a21 iterative_episode_refiner/state_machine.py
- Which message: go to go (the rejection a Designer's plan proposal gets back, and the response template).
- Trigger: commit message: "fix(refiner): identify exact plan coverage corrections" (no body). `docs/openchia/unified_episode_test_harness_receipts.md`, section "Live Designer feedback defect and cancellation, 2026-10-03": "The missing/extra distinction matters to the next repair decision." and "The fix retains exact-key equality but reports both missing and unexpected keys. Proposal guidance also shows complete artifact-reference objects instead of suggesting ID strings." Prompt not identified.
- What the run or review showed: same section: "The Designer then proposed two plans. Each covered all 16 assigned contribution keys and included one extra, preservation-only key. Both were rejected with "plan must cover the assigned contribution," although neither omitted a contribution key." `docs/openchia/acceptance/setup_inputs.json`: "Correct misleading host feedback: both rejected Designer plans contained all contribution keys plus one preservation-only key."
- Before:
  ```python
      raise ValueError("plan must cover the assigned contribution")
  ...
  "requirement_mapping": {
      "original requirement key": "how the design meets it"
  ```
- After:
  ```python
      raise ValueError(
          "plan requirement_mapping must contain exactly the assigned "
          f"contribution_requirement_keys: missing={sorted(required - provided)!r}, "
          f"unexpected={sorted(provided - required)!r}. "
          "Keep preservation-only requirements separate; do not add them "
          "to requirement_mapping."
      )
  ...
      "each exact assignment contribution_requirement_keys entry": (
          "how the design meets it; include every contribution key "
          "and no other keys, including preservation-only keys"
  ```
- The rejected Designer is now told which keys are missing and which are extra, where before it was told only that coverage failed.

### 2026-10-04 d75f85aa5b iterative_episode_refiner/reports.py
- Which message: up (what a parent receives from a completed child).
- Trigger: commit message: "Require parent-owned Episode reports and remove automatic artifact expansion" (no body). `docs/openchia/episode_communication.md`, created in this commit: "The stored child report, execution history, artifact references and provenance are audit material, not a second parent-input channel. Short aliases for hashes are not findings." `docs/openchia/iterative_episode_refiner_contracts.md`: "The parent report supplies only its declared measurements and sections. It does not append child histories, full admissions, source packages or provenance hashes." Owner's prompts, all before the commit (session 01a0abd4):
  - 2026-10-04 13:29: "That's unfortunately on the child reports. The whole point of the child reports is to be a super-compressed version of the information only. Not some verbose statement. If needed, we may need to think through what information is reported out. I don't know that the parent will use the hash strings for anything ever, if I'm right. So 60% of the context can go right away. Can you streamline this synthesized reporting better based on the above?"
  - 2026-10-04 13:34: "But I wonder in terms of selecting a measure and so on, should the reports not be organized as output per measure type? You know, so the parent knows what has been working and what has not been working at a glance? I'm not sure it needs exact references."
  - 2026-10-04 14:19: "Okay, so confirm this for me yes or no. The cheat was that the episode took the child report and reused it for the parent report."
  - 2026-10-04 14:26: "Come up with some enforcement principles here for the communication. Here are a few starters. The communication cannot include the stored child report period. The parent communication cannot contain child hashes which will never be used and maybe we ought to limit other "known" things that a parent will never use but a child will internally."
- What the run or review showed: no run record in the commit or documents; the prompts above are the account.
- Before: `report_overview` as in the 2026-10-03 case above (`report_ref`, `source_head_ref`, `check_states` with `check_key` and `observation_ref`, `details_query`), plus, from `succession.py`:
  ```python
  prior_reports = [row.record for row in view.entries("report")
                   if Ref.from_record(row.record.body["assignment_ref"]) in prior_refs][-8:]
  ...
      "predecessor_reports": [report_overview(report) for report in prior_reports],
      "returned_assignments": returned,
  ```
- After:
  ```python
  def report_overview(record):
      """Deliver the caller's stored projection, never expand its audit record."""
      return record.as_record()["body"]["return_value"]
  ...
      body["return_value"] = project_return(view, assignment, body)
  ...  # method_loop/communication.py, ParentReport
                  if any(identifier in value for identifier in identifiers):
                      raise ValueError("parent report contains a child audit identity")
  ```
- The parent receives only the projection its own request asked for, grouped by named measurement, and any report holding a child's audit identifier is rejected.

### 2026-10-04 d75f85aa5b iterative_episode_refiner/runtime_proposals.py, method_loop/communication.py
- Which message: down (the child assignment a parent proposes, which now carries the form of the return).
- Trigger: commit message as above. `docs/openchia/episode_communication.md`: "Each parent asks for the information needed to make its next decision." and "Every invocation by an active parent carries `EpisodeRequest.report_contract`. Both the child wrapper and Episode entry reject a missing contract before child execution." `iterative_episode_refiner_contracts.md`: "Explicit Measure assignments request new grounded coverage by purpose and original requirement location; ordinary continuation does not choose measure hashes." and "Every child path declares a return." Owner's prompts, before the commit (session 01a0abd4):
  - 2026-10-04 13:37: "Okay, so point 1 is kind of a repeat of what we've said before. And the rest is logical follow on. So that makes me think that (1) we actually did this already and it failed b/c the parent asked for the hashes -- confirm or deny this and (2) we ought to provide some guidance for what the measurement contract are rather than just leave it up to the parent to fail again in the same way. First get the fact on the ground from the trace and then tell me how accurate or inaccurate my read is."
  - 2026-10-04 13:41: "Okay. I'm going to summarize this my own way and you confirm or deny. I gave you the exact design requirement for parent episode calling for it's own return format from the child episodes. I maintain point 1 is my exact instruction and design intention. That is fact. My interpretation is that you misinterpreted that to only one part of the episode design and not every parent-child contract. Is that correct?"
  - 2026-10-04 14:14: "Just to make sure, you are making this change systemically and as a requirement for episodes, right? Which means materialization needs to talk about this as well and that this parent child communication must be part of the enforced method_loop code. Does that make sense? This is not a one off for the refiner - to be 100% clear. This is a full on code requirement for all episode-child relationships. The only episode that does not require this is the parent at the top which has nowhere to report upward."
- What the run or review showed: no run record in the commit or documents; the prompts above are the account.
- Before:
  ```python
  _ASSIGNMENT_SHAPE = {
      "role": "one permitted child role",
      "contribution_requirement_keys": ["original requirement key"],
      "owned_slice_keys": ["a parent's declared slice key"],
      "local_measure_ref": {
          "artifact_id": "an admitted measure; for role=measure use measure_admission_policy.adequacy_measure_ref exactly",
          "content_hash": "its exact hash",
      },
      "acceptance_measure_ref": {"artifact_id": "an admitted acceptance measure", "content_hash": "its exact hash"},
      "supersedes_assignment_refs": [{"artifact_id": "returned direct-child assignment ID; use [] for new work", ...}],
      "prerequisite_refs": [{"artifact_id": "returned openchia.refinement.measure_prerequisite artifact ID; ...", ...}],
  ```
- After:
  ```python
      "requirements": ["original specification requirement address"],
      "return_contract": RETURN_SHAPE,
      "replace_previous": "true to replace the most recently returned child of this role for these requirements; otherwise false",
      "prerequisites": [{"kind": "Copy from a returned open_decisions entry marked assignment_prerequisite=true; ...", ...}],
  ...
  RETURN_SHAPE = {
      "decision": "the decision this child result must help its parent make",
      "measurements": [{"name": "a descriptive heading for this measurement, not an identifier",
                        "purpose": "local, acceptance, composition, adequacy, question, or support",
                        "requirements": ["requirement addresses from the assigned scope"]}],
      "include": ["select needed sections: candidate_changes, investigation_findings, "
                  "measurement_findings, check_review, open_decisions"],
  ```
- Every assignment a parent writes now states the decision, measurements and sections it wants back, and names work by specification address and booleans where it used to copy artifact IDs and hashes.

### 2026-10-04 d75f85aa5b iterative_episode_refiner/runtime_proposals.py (`measure_request.purpose`)
- Which message: down (what a parent tells EstablishMeasure to measure).
- Trigger: commit message as above. `docs/openchia/episode_communication.md`, "Verification boundary": "The revised format names the categories and gives field-specific rejection feedback. It also identifies returned prerequisite requests separately from general evaluation gaps." Prompt not identified.
- What the run or review showed: same document: "That experiment was cancelled after it exposed an ambiguous measurement-request instruction: `purpose` was described as a judgment but required a literal category." (The wording the cancelled run used is not in any commit found; the last committed wording is shown below.)
- Before:
  ```python
  "measure_request": "null except for EstablishMeasure: {purpose, requirement_keys}",
  ```
- After:
  ```python
  "measure_request": (
      "For role=measure, supply {purpose, requirements}. purpose is one literal category: "
      "local (implementation progress), acceptance (independent part acceptance), "
      "composition (whole-scope acceptance), or adequacy (instrument quality). "
      "requirements contains exactly the assignment's requirements. Explain the work in goal. "
      "For other roles supply null."
  ),
  ...
          "measure_request.purpose must be one literal category: local, acceptance, "
  ```
- The parent is told the four literal values `purpose` accepts and what each means, and a wrong value is rejected with a message naming them.

### 2026-10-04 2bcfca0644 iterative_episode_refiner/model_inputs.py
- Which message: go to go (what a refiner Episode's prompt shows of its own earlier iterations), plus the parent role instructions.
- Trigger: commit message: "Expose measured iteration history to refinement decisions" (no body). Code comment added: "The method supplies the latest relevant child reports, not their complete history. Preserve the parent's measured iteration outcomes so an unchanged prerequisite return cannot look like a first attempt on every model call." `docs/openchia/episode_communication.md`: "These values come from committed unit receipts, not model summaries. This window limits context, not execution. Replacing the latest child report must not hide repeated zero-yield decisions." Prompt not identified (the owner's review prompts of 2026-10-04 23:27 to 23:44 come after this commit; see the next case).
- What the run or review showed: not recorded beyond the comment above.
- Before:
  ```python
      return {
          "measurements": measurements,
          "evaluation_availability": {
  ```
- After:
  ```python
          "iteration_history": {
              "completed_units": len(units),
              "recent_units": [{
                  "ordinal": unit["ordinal"],
                  "candidate_changed": unit["candidate_before_ref"] != unit["candidate_after_ref"],
                  "realized_yield": unit["realized_yield"],
                  "disposition": unit["disposition"],
              } for unit in units[-8:]],
          },
  ...  # refinement_contract.py, Designer
          "Use iteration_history to recognize repeated zero-yield prerequisite calls. Do not send "
          "the same unavailable judgment back to Measure with only a reworded goal. "
  ```
- The Episode's prompt starts showing a count of its completed units and four numbers each for the last eight, and its instructions tell it to use them to notice repeats.

### 2026-10-05 33efc42fb3 iterative_episode_refiner/model_history.py
- Which message: go to go (the same `iteration_history`).
- Trigger: commit message: "Connect Implementer coding agents and preserve refinement progress" (no body). Module docstring: "Full within-invocation history, projected from existing committed evidence. This is working input, not a child report or an instruction channel. Rejected outputs remain data; remembering a proposal does not admit it or award credit. No recency window or model-authored summary hides earlier attempts." `docs/openchia/episode_communication.md`: "There is no last-N cutoff, invented effort classification, or model summary. Earlier failed attempts remain visible even when the latest feedback changes." and "This is the Episode's own working history. It does not change how its children synthesize reports, which reports the method delivers, or what it returns to its parent." Owner's prompts (session 01a0fd3e):
  - 2026-10-04 23:36: "No, you are missing my point. The parent gets info from the child episode. the parent does not get info from itself the same way. you needed, i thought, more info from the child failures so the parent could make a better next choice. perhaps I am making assumptions and am wrong. But if not, then why the parent message change rather than teh child episode change? are you hoping that by changing what the parent says it needs, the designer will change teh child report? I'm trying to be precise about what exactly changed here."
  - 2026-10-04 23:43: "so okay, that might be right in spirit but wrong in implementation. 8 is for one fucking random. two, you were told before what to do here. and it wasn't this. yes, the parent needs information summarized in some way from the past. but why 8. why not all? that woudl have been better if you did not have a meaningful way to summarize. all 8 does is allow limit cycles that are 8 steps long. do you understand the problem and do you recall what i said about summarizing by type of efforts? this type of effort failed... so try another is kind of the implied message to the reasoner. if you can't do that in the parent side itself (i had told you this about how the child should summarize trends to the parent), then teh full history will do"
- What the run or review showed: the prompt of 23:43: "all 8 does is allow limit cycles that are 8 steps long."
- Before: the `units[-8:]` dict of the previous case (`ordinal`, `candidate_changed`, `realized_yield`, `disposition`).
- After:
  ```python
          history.append({
              "ordinal": body["ordinal"],
              "evaluation_results": results,
              "candidate_changed": body["candidate_before_ref"] != body["candidate_after_ref"],
              "realized_yield": body["realized_yield"],
              "disposition": body["disposition"],
              "open_decisions": _open_decisions(view, call.assignment, {...}, catalog),
          })
      return {"completed_units": len(history), "units": history,
              "proposals": _proposals(session, view, call)}
  # each proposal: "task", "output", "status": "rejected" or "recorded", "rejection_reason"
  ```
- The prompt shows every completed unit of the invocation, with its check results and open decisions, and every earlier proposal with its rejection reason, where it showed four numbers for the last eight units.

### 2026-10-06 758b146389 iterative_episode_refiner/state_machine.py
- Which message: go to go (the plan rejection fed back to the Designer).
- Trigger: commit message: "Use specification addresses in plan rejection feedback. Live refinement events 1767, 1776 and 1787 showed the host returning internal requirement IDs, the Designer copying them into requirement_mapping, and the address resolver rejecting them one by one. Project missing and unexpected requirements through the existing canonical specification-address function. Keep the admission predicate unchanged." Prompt not identified.
- What the run or review showed: as in the commit message: "the Designer copying them into requirement_mapping, and the address resolver rejecting them one by one."
- Before:
  ```python
          raise ValueError(
              "plan requirement_mapping must contain exactly the assigned "
              f"contribution_requirement_keys: missing={sorted(required - provided)!r}, "
              f"unexpected={sorted(provided - required)!r}. "
  ```
- After:
  ```python
          missing = sorted(requirement_address(catalog[key]) for key in required - provided)
          unexpected = sorted(requirement_address(catalog[key]) for key in provided - required)
          raise ValueError(
              "plan requirement_mapping must contain exactly the specification "
              "addresses in assignment.requirements: "
              f"missing={missing!r}, unexpected={unexpected!r}. "
  ```
- The rejection names the missing and extra requirements by the specification addresses the Designer is meant to write, not by the host's internal keys.

### 2026-10-06 5032e57b71 iterative_episode_refiner/report_contract.py
- Which message: up (measurement findings in a child's return).
- Trigger: commit message: "Preserve recorded check reasons in refinement reports" (no body). Code comment: "A blocker explanation steers the parent without expanding its audit evidence." `docs/openchia/episode_communication.md`: "Refiner measurement findings retain a check's recorded textual `reason` alongside status, diagnostics and applicability. This lets the parent distinguish an absent source or prerequisite from a failed implementation." Prompt not identified.
- What the run or review showed: not recorded.
- Before:
  ```python
      if isinstance(original, (int, float, bool, str)) or original is None:
          result["value"] = original
      else:
          result["observation"] = "structured evidence retained in the stored check result"
      if isinstance(original, Mapping) and "diagnostics" in original:
  ```
- After:
  ```python
      else:
          result["observation"] = "structured evidence retained in the stored check result"
      if isinstance(original, Mapping) and isinstance(original.get("reason"), str):
          # A blocker explanation steers the parent without expanding its audit evidence.
          result["reason"] = original["reason"]
      if isinstance(original, Mapping) and "diagnostics" in original:
  ```
- Each check outcome in the return can carry the check's recorded reason text, where structured observations were reduced to a fixed placeholder sentence.

### 2026-10-06 cb10b581fa iterative_episode_refiner/model_inputs.py, report_contract.py
- Which message: down (the requirements and measurements an assigned Episode sees as its work).
- Trigger: commit message: "Separate assigned refiner work from preservation context. Project contribution requirements and measurements separately from inherited regression obligations. Preserve all requirement descriptions, outcomes, applicability, missing coverage, evaluation availability, and parent return contracts." Code comment: "A descendant inherits the wider scope for regression protection. Its own work remains the parent's selected contribution, not that entire scope." `docs/openchia/episode_communication.md`: "This separation keeps a part's implementation plan focused on its assigned work." Prompt not identified.
- What the run or review showed: commit message: "Checked against the real orbital campaign in a read-only transaction: Designer measurement rows split from 114 to 15 assigned plus 99 preservation". A follow-up review commit d5ce09a65a ("Address refiner context and terminal publication review") added: "The assignment header and detailed preservation context use the same filtered requirement set."
- Before:
  ```python
      requirements = assigned_addresses(session, assignment, "scope_requirement_keys")
  ...
          "requirements": {
              requirement_address(catalog[key]): {...} for key in scope
  ```
- After:
  ```python
      requirements = assigned_addresses(session, assignment)
      preservation = [
          address for address in assigned_addresses(session, assignment, "preservation_requirement_keys")
          if address not in requirements
      ]
  ...
              ("requirements", assignment.body["contribution_requirement_keys"]),
              ("preservation_requirements", [...]),
  ...
              ("measurements", requirements),
              ("preservation_measurements", preservation),
  ```
- The child sees its own assigned contribution under `requirements` and `measurements`, and the wider inherited scope separately under `preservation_requirements` and `preservation_measurements`, where all of it came as one list.

### 2026-10-06 1db5445f27 iterative_episode_refiner/runtime_proposals.py, report_contract.py
- Which message: up (a measurement prerequisite returned to the parent, and forwarded further up).
- Trigger: commit message: "Carry actionable explanations with measurement prerequisites" (no body). `docs/openchia/episode_communication.md`: "When EstablishMeasure returns a prerequisite, its model proposal includes a brief `explanation` of the missing observation, grounding or capability, why the available routes cannot supply it, and the concrete work its parent needs to assign. The original explanation accompanies `open_decisions` and follows an exact need through upward forwarding and subsequent assigned-prerequisite input." and "It grants no execution capability, establishes no check adequacy and earns no credit." Prompt not identified.
- What the run or review showed: not recorded.
- Before:
  ```python
      choice = exact(proposal["prerequisite_request"], {"kind", "purpose", "requirements"}, "measurement need")
  ...
          "prerequisite_request": {"need_key": selected[0]["need_key"]},
  ...
               "requirements": [requirement_address(catalog[key]) for key in need["requirement_keys"]]}]
  ```
- After:
  ```python
                          "explanation": (
                              "Briefly identify the missing observation, grounding or capability, "
                              "why the available check-design/acquisition routes cannot supply it, "
                              "and the concrete prerequisite work your parent needs to assign. "
                              "This is your diagnostic reasoning, not a new authority grant."
                          ),
  ...
               "requirements": [requirement_address(catalog[key]) for key in need["requirement_keys"]],
               **({"explanation": record.body["explanation"]} if "explanation" in record.body else {})}]
  ```
- A returned need now carries the child's own short account of what is missing and what the parent should assign, alongside its kind, purpose and requirements.

### 2026-10-06 0eb9464bf2 iterative_episode_refiner/runtime_proposals.py
- Which message: down (the response template a Designer fills in).
- Trigger: commit message: "Prefill contribution mappings and illustrate prerequisite envelopes" (no body). Code comment: "One scoped example teaches the envelope without duplicating the whole assignment or selecting the Designer's next operation for it." `docs/openchia/episode_communication.md`: "The example teaches the envelope; the Designer still chooses the operation, scope and return contract from its actual findings". Owner's prompt, ten minutes before the commit (session 01a0abd4), 2026-10-06 15:39: "This does make it seem like us intervening in the template is likely to yield something positive overall. The free form is good, but there is a balance: &#32;contribution-prefilled response templates, a concrete prerequisite-format example, clearer readiness labels, and a compact child-capability summary These sounded like the right suggestions to address. Is that correct?"
- What the run or review showed: not recorded in the commit or documents beyond the four suggestions the prompt quotes.
- Before:
  ```python
  def proposal_schemas(role):
  ...
                          "each assigned contribution requirement address": (
                              "how the design meets it; include every contribution key "
                              "and no other keys, including preservation-only keys"
                          )
  ```
- After:
  ```python
  def proposal_schemas(role, contribution_requirements):
  ...
                              address: "Explain how this design meets this assigned requirement."
                              for address in contribution_requirements
  ...
          schemas["design"]["format_example"] = {
              "guidance": ("This example shows the complete JSON nesting for a new local-measure "
                  "prerequisite. ... All child assignment fields, including role and writable_paths, "
                  "belong inside prerequisite. Return just the chosen one_of response shape."),
              "response": {"prerequisite": {"role": "measure", "goal": "Establish local checks ...",
                  "requirements": example_requirements, ...}},
  ```
- The template arrives with the Designer's actual requirement addresses already filled in as keys, plus one complete worked example of a child assignment, where it gave a placeholder key and a rule.

### 2026-10-06 829da7c1c0 iterative_episode_refiner/runtime_proposals.py
- Which message: down (the Parts response template for assigning a nested child, and its rejection).
- Trigger: commit message: "Align nested Parts guidance with requirement-slice admission. The live orbital refinement campaign rejected three same-scope Parts proposals. Its response template suggested narrowing goal text while retaining a single requirement, but assignment admission requires fewer owned requirement slices. Describe the supported Designer route for unchanged scopes and report the actual child/parent slice counts. Preserve the admission predicate and all measurement obligations." Prompt not identified.
- What the run or review showed: as in the commit message: "rejected three same-scope Parts proposals".
- Before (added 2026-10-06 16:11 in d5ce09a65a, "Address refiner context and terminal publication review"):
  ```python
                              "Precise behavioral contribution. For a nested Parts child, "
                              "prefer a smaller requirement set to give it a distinct part "
                              "of the work. When one requirement covers several steps, "
                              "describe the narrower behavioral contribution here while "
                              "retaining that requirement address."
  ...
              raise ValueError("nested Parts requires a proper behavioral sub-scope")
  ```
- After:
  ```python
                              "Precise behavioral contribution. A nested Parts child owns "
                              "a nonempty proper subset of the parent's assigned requirement "
                              "slices, selected through requirements. Assign a Designer "
                              "when the work retains the parent's complete requirement set, "
                              "including a single remaining requirement; describe its "
                              "focused implementation contribution here."
  ...
                  "nested Parts requires fewer owned requirement slices than its parent "
                  f"(child={len(body['owned_slice_keys'])}, "
                  f"parent={len(parent.body['owned_slice_keys'])}). "
  ```
- The template stops inviting a narrower goal text over the same requirement, which admission refused, and the rejection now states both slice counts and the route admission accepts.

### 2026-10-07 c23206770e iterative_episode_refiner/model_inputs.py, measure_design.py
- Which message: down (the working input of the Question Episode assigned to review a checking program).
- Trigger: commit message: "Give check reviewers the actual candidate materialization" (no body). Code comment: "Author and reviewer need the same real input shape: synthetic fixtures can contain fields that the host's candidate plan never supplies." `docs/openchia/implementer_coding_workspace.md`: "This distinguishes the host input shape from synthetic fixture metadata; a fixture cannot establish that a host field exists. Additional authority or lifecycle claims still require supported observations." Prompt not identified.
- What the run or review showed: not recorded beyond the comment and document above.
- Before:
  ```python
      if call.assignment.body["role"] == "measure":
          from .materialization_edits import stored_plan

          context["checking_target_materialization"] = stored_plan(view, view.candidate)
  ```
- After:
  ```python
      if assignment.body["role"] == "measure" or (
          checking.get("review_assigned")
          and checking["current_design"]["program"] is not None
      ):
          result["checking_target_materialization"] = stored_plan(view, view.candidate)
  ...
                  "checking_target_materialization is the exact candidate-plan value "
                  "passed to the program as materialization. Use its actual fields when "
                  "designing or reviewing observations. Control fixtures are synthetic "
                  "inputs, not a definition of the host schema; ..."
  ```
- The reviewer of a checking program now receives the real candidate plan the program will read, with a note that fixtures do not define that shape, where only the program's author received it.

### 2026-10-09 6bd2d01545 episode_builder/emitter.py, iterative_episode_refiner/transcription.py
- Which message: go to go (what the module emitter's next attempt is shown after its output is rejected). Author: Andreas Wilke.
- Trigger: commit message: "fix(refiner): emitter validation rejections are feedback, not a fatal model failure. A transcription turn turned any emitter exception into a coding-turn error, which the Implementer reports as ModelCallFailed and which stops the owning Run." Code comment: "The model's raw source when validation rejected it, so a caller can hand the rejection back for repair instead of losing the attempt." Prompt not identified.
- What the run or review showed: commit message: "On 2026-10-09 a 598 s Qwen3.8-27B emission that the emitter's own validation rejected (goal_view_mutable) ended a mango build that way."
- Before:
  ```python
          return complete_module_source(
              source,
              contract=contract,
              plan=plan,
              ...
          )
  ```
- After:
  ```python
          except EpisodeEmissionError as exc:
              exc.rejected_source = source
              raise
  ...
                  **({"rejected_previous_emission": dict(repair_feedback)} if repair_feedback else {}),
  ...
                      rejection = {"code": exc.code, "field_path": exc.field_path, "detail": exc.detail[:2048]}
                          feedback = {**rejection, **({"rejected_module_source": exc.rejected_source}
  ```
- A rejected emission comes back to the next attempt as `rejected_previous_emission` (code, field path, detail, rejected source), where it ended the Run.

### Uncommitted (working tree; ADR 0011 dated 2026-10-08) iterative_episode_refiner/runtime_proposals.py, model_inputs.py, function_library/refinement_contract.py
- Which message: down (the child-assignment schema and assignment header each role sees).
- Trigger: `docs/adr/0011-episodic-refinement-and-materialization-api-authority.md` (untracked): "Instructions to leave the spec alone are insufficient when the supplied tools or proposal format offer a way to edit it. An empty `writable_paths` field still presents source writing as part of a role's vocabulary." and "Prompt-only prohibitions and universal assignment schemas with empty write lists are also rejected. They advertise operations a role does not own and depend on the model interpreting that distinction correctly." and "Support never receives or supplies `writable_paths`. The field is absent, not an empty list to fill." Code comment: "The model sees only grants its role can hold. Durable assignments retain the complete host record so admission can reject unauthorized grants independently." `docs/openchia/iterative_episode_refiner_episodes.md` (uncommitted edit): "Extra grant fields are rejected rather than accepted as empty placeholders." Prompt not identified (the sources file leaves out the OpenChia conversation from 2026-12-03 on).
- What the run or review showed: not recorded.
- Before:
  ```python
      "writable_paths": ["an exact path within the parent's editable scope"],
      "materialization_targets": ["an exact assigned Materialization Spec target; [] for source-only or read-only children"],
  ...
                      "writable_paths": [],
                      "materialization_targets": [],
  ...
      "declares role, goal, requirements, writable_paths, materialization_targets, return_contract, "
      "measure_request, replace_previous and prerequisites. Unneeded grants are empty. "
  ```
- After:
  ```python
  ASSIGNMENT_GRANTS = MappingProxyType({
      role: {
          "designer": ("writable_paths", "materialization_targets"),
          "implementer": ("writable_paths",),
          "materialization_implementer": ("materialization_targets",),
      }.get(family, ())
      for role, family in ROLE_SPECIALIZATION.items()
  })
  ...
              **{field: list(assignment.body[field]) for field in ASSIGNMENT_GRANTS[role]},
  ...
      "and prerequisites, plus only the selected role's grants shown in its response schema. "
  ```
- A role with no write grant no longer sees or fills `writable_paths` or `materialization_targets`, even as empty lists, in its header, its instructions or the child-assignment schema.

---

## Other kinds of edit seen

- Response template offered a choice that admission refuses (prerequisite child roles, 921ff28d8a; `approved_review` oracle kind, ae343f2a73): 2 further.
- Working context carried by a stored reference in place of an inline copy, to stay under the Run's frame limit (e057b17b29, fefddce95b, d8d8359132): 3.
- An inherited measurement prerequisite kept attached to an assignment, or allowed to pass down or back up its exact lineage (b71b26157c, 8c28871e7e, c3109faa23, 863c35d402, 81d449bab1, 03d1507b7e): 6.
- A fact that admission checks added to the working input (`implementation_measure_coverage`, 20330582c3; Builder `required_module_contract` and `structural_binding_contract`, 6f12ca79b4; fixed controller selections in planning context, ae343f2a73): 3.
- Checking Episodes given more of the candidate (scoped candidate source to the reviewer, 92b3379fe1; assigned checker sources to Implementer diagnostics, 48f70866f9): 2 further.
- Choices listed in the input filtered to the assigned purpose (execution-binding choices, 238f5a06bc): 1.
- Identical content shown once in a prompt and referenced by name (`shared_fixture_sources`, 2980de8d8e): 1.
- Role instructions extended with how to stage work or scope a child (`_MEASUREMENT_STAGING`, 1335acc6ad; child `requirements` guidance, 67a74c0f2f): 2.
- What the parent is told a Question child can do, changed from "not a general repository reader" (6f12ca79b4) to read-only research operations and a candidate catalog (def61cccee, 1f672fd4e7): 2.
- Scoped experiment diagnostics kept in the feedback of the next iteration (3d3abe87e7): 1.
- Deferral reason and exact conflict references returned with a deferred evaluation (0b65d6a5ff): 1.
- The whole child-to-parent record replaced (`ChildEpisodeUpdate` with `spec_hash`, `checkpoint_hash`, `accepted_result_ids` deleted; `handoff_library.ChildResult` added, 5baa5a3b7d); trigger not recorded: 1.
- Builder emitter prompt shown signatures or the import surface, or told why output was rejected (Andreas Wilke: 6b67b5ce42, 28b0d23f03, 41ca0901a3, 899de60a8b, c8471c4d99, 417af71c44): 6.
