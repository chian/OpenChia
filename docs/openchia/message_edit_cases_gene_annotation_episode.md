# Message edit cases: gene_annotation_episode

Mined on 2026-12-07 from `/home/chia/repos/gene_annotation_episode` (read-only git: log, show, grep) and from
`docs/openchia/episode_message_passing_sources.md`. The repository's history starts at an import on 2026-10-30, and
everything up to 2026-11-10 arrived in a few bulk commits (`1019717c3`, `078b77668`), so edits made before 2026-11-07
cannot be seen one by one; the earliest cases below are recorded in documents those bulk commits carry. Commit times
are the commit's own local time. Prompt timestamps are as the sources file gives them.

Paths are shortened: `root/` is `gene_annotation_episode/episodic_workflow/root/` (before 2026-11-24 the arms sat
one folder lower, under `root/a101/`, `root/a105/` and so on).

---

### 2026-11-07 078b77668 gene_annotation_episode/episode_work_report.py (with a101..a110_work_report.py)
- Which message: up (what a parent or the root is shown of its children's completed work).
- Trigger:
  - Commit message: "Save first combined genome annotation draft" (bulk commit; it says nothing about why).
  - Ledger (`docs/EVIDENCE_AXIS_LEDGER.md`, "Shared action/result/credit reporting"): "On 2026-11-07 the user requested the first communication-audit issue fixed for A101–A104, A107/A110 and the other shared report consumers, with a separate subagent for each axis."
  - Owner's prompt, 2026-11-06 23:54 (codex, 01a18ef4): "so that is pretty much teh same mistake as before in principle. fix all the the issues you marked under your first bullet point: - Shared parent/root reports: actions, results and earned credit appear separately, forcing the receiver to reconstruct their connection. This affects A101–A104, A107/A110 and several other episode types. - send a subagent for each to speed this up"
  - Owner's prompt that ordered the audit, 2026-11-06 23:04 (codex, 01a18ef4): "check all other evidence axes in the entire repo for reports that violate the 'easy to read' or 'vibed feedback' instead of concrete progress (credit) report with past actions. send a subagent to do this across all episode communications"
- What the review showed: the audit's own words, as the owner's prompt quotes them: "actions, results and earned credit appear separately, forcing the receiver to reconstruct their connection."
- Before: only the audit's words survive (above); the old presentation code arrived and was replaced inside the same bulk commit.
- After (ledger): "Original selected work, actual returned results or concrete failures, and original receiver/parent completion credit appear together. Saved scientific quantities and explicitly delivered child-local credit retain their own meanings. Received names resolve in place; the report creates no new judgment, scientific score, credit event or action."
  New module header: `VERSION = 'completed_action_reports_v1'`; `_BODY_FIELDS` strips `'text', 'content', 'body', 'provider_result', 'stdout', 'stderr', 'raw_output', ... 'instructions', 'input_schema', 'output_schema', 'schema', 'contract', 'initial_report_json', 'report_schema'` from what is shown.
- In plain words: the receiver now gets each past action on one row with its result and the credit it earned, instead of three lists it had to match up.

### 2026-11-07 078b77668 gene_annotation_episode/shared_information.py
- Which message: up (an axis offering evidence to its parent; a parent answering a child's information need).
- Trigger:
  - Commit message: "Save first combined genome annotation draft" (bulk).
  - Ledger, "Additional communication source changes, 2026-11-07": "Shared-information offers no longer accept an agent-written evidence-summary paragraph."
  - Owner's prompt that ordered the audit, 2026-11-06 23:04: quoted in the case above ("'easy to read' or 'vibed feedback' instead of concrete progress (credit) report with past actions").
- What the review showed: recorded only as the change; the ledger adds: "Old authored paragraphs remain in immutable artifacts but are omitted from current message presentation."
- Before:
  ```
  {'name':TOOLS[1],'description':'Publish availability of actually received evidence to the shared parent, preserving scope and qualifications. ...',
   'input_schema':obj({'target_ref':reference,'evidence_refs':references,'qualification':text})},
  {'name':TOOLS[2],'description':'As an ancestor coordinator, record disposition of a descendant information need and explicitly deliver received evidence. ...',
  ```
- After:
  ```
  {'name':TOOLS[1],'description':'Offer the immediate participating parent selected evidence already received and within scope. Select the actual saved grading or scoring-sheet records when offering graded results. The host displays their existing saved values, conditions and limitations after receipt; supply no additional evidence assessment. ...',
   'input_schema':obj({'target_ref':reference,'evidence_refs':references})},
  {'name':TOOLS[2],'description':'... Fulfilled and partially fulfilled replies carry saved results and their qualifications through the receipt boundary without an additional assessment paragraph. For unavailable or superseded information, supply the operational reason. ...',
  'reason':{**text, 'description':'Operational reason for unavailable or superseded information. Evidence results and qualifications come from saved grading, not a rewritten assessment.'}
  ```
- In plain words: the parent no longer receives a model-written `qualification` paragraph with an evidence offer; it receives the selected records, and code shows their saved values and limitations.

### 2026-11-10 efd7c722a gene_annotation_episode/execution_episodes.py, scientific_process_episodes.py, composition_information.py
- Which message: up (a running BLAST job's status, passed from the job child through the scientific parent to the root).
- Trigger:
  - Commit message: "Return BLAST waiting status through evidence parents" (no body).
  - Owner's prompt, identified by date and subject, 2026-11-10 13:23 (codex, 01a1c1b4): "build that and make it so the root can use it. go over the subtree structure with me during the wait. Will it pause the whole subtree corresponding to the evidence axis and go back up to root for a separate axis? or will it roll up through the parent with that info for the parent to make a decision (and always pass this waiting status to all parents so it will make decisions as it needs to)"
- What the run showed (ledger, "2026-11-10 combined-genome BLAST scheduling update"): "The first NC_001542.1 combined pilot was stopped after its direct A101 `public.blast.search` submitted BLASTX to `nr` and held the scientific child inside a status loop."
- Before (ledger, the only record): the direct search "held the scientific child inside a status loop"; the old parent and root views were not recovered from the bulk history.
- After (ledger): "The scientific owner sees the original jobs it received. The annotation root sees compact per-annotation/A101/subject counts, one actionable handoff and its latest saved estimate, without making a new NCBI request. Required child return facts carry handoff and monitor identities through the scientific parents. A still unresolved original job makes the root's A101 additional-credit forecast unidentifiable, so the existing per-axis forecast cutoff cannot mistake the temporary zero credit for a completed negative result."
- In plain words: the root now receives, through each parent, counts of waiting jobs, one handoff and the latest wait estimate, so it can choose other work while a job runs.

### 2026-11-10 a6e47d3b8, 3af70abe2, 3970d485b gene_annotation_episode/runtime.py, communication.py, signed_evidence_root.py
- Which message: down (the return form the root attaches to a child's commission).
- Trigger:
  - Commit messages: a6e47d3b8 "Derive combined root child return form from bound facts"; 3af70abe2 "Supply child return envelope at shared form boundary"; 3970d485b "Keep child return construction in root binding".
  - Ledger (3970d485b): "A later shared envelope implementation was removed because it imposed one form rule across unrelated episode tasks."
  - Owner's prompt, between 3af70abe2 (15:05) and 3970d485b (15:33), 2026-11-10 15:11 (codex, 01a1c1b4): "there should be no shared child return form compiler --- every episode has it's own private bindings... this is one of the rules I just went over with you"
  - Ledger (a7ab37072, 20:19): "Other parent episodes still select and freeze their own return forms for each child commission; those forms belong to the commissioning episode."
- What the run showed (ledger, a6e47d3b8): "The NC_001560.1 combined retry was manually interrupted after 496 seconds and seven root model calls. Its root committed one proposed annotation, then repeatedly submitted invalid scientific-child return forms: one omitted the JSON Schema object declaration and another requested an unavailable `proposed_annotations` source. The run submitted no BLAST job and completed no evidence-axis child."
- Before: the root's model wrote the child's return form as text in its action (`selection['schema_json']`, `selection['initial_report_json']`), compiled by `_compile_form(selection['schema_json'], self.report_sources(role))`.
- After (3970d485b, the root's own binding):
  ```
  def child_return_sources(self, parent, role):
      """This root task's direct scientific return, chosen by its binding."""
      ...
      return ('scientific_process_results', 'committed_record_refs')

  def child_return_form(self, parent, role):
      ...
      return {'type': 'object', 'properties': {
          name: {'$ref': 'episode-fact:' + name} for name in sources},
          'required': list(sources), 'additionalProperties': False}
  ```
  and in the action schema (a6e47d3b8): `# This edge returns the binding's declared facts. The parent chooses the work, not the wire format.` `properties.pop('schema_json')` `properties.pop('initial_report_json')`
- In plain words: the root's model stopped writing the child's return form; the root's own binding builds it from two declared facts, and the intermediate step that did this in one shared compiler for every episode was taken back out.

### 2026-11-19 (committed in 77de9d8ef, 2026-11-21 00:07) root/a101/sequence_homology_evidence/run/ and its six children: task.py `BRIEF`, messages/read_from_parent.py `OBJECTIVES`
- Which message: go to go (the literature episodes' model request) and down (the objective the head sends).
- Trigger:
  - Commit message: "Other windows' work in progress across the axes, committed at the owner's request before the episode-contract move" (bulk; no reason).
  - Ledger heading: "2026-11-19 — A101 literature episodes: a commission-specific brief replaces the old investigation text".
  - Prompt not identified.
- What the run showed (ledger, after the change): "In the model run seven literature episodes ran four units each with credit 0. ... The five commissioned with `evidence_about_aligned_homolog` issued only `state_query` and wrote no report: 13 of their 20 calls were refused with `subject_outside_assigned_scope`". No failure before the change is recorded.
- Before (ledger, its only words on the old state): "the old shared text was 14,410 to 14,639"; the outcome shown was "the last outcome alone". The ledger implies, by saying the new context has none, that the old one had a yield table, time accounting and `current_report_update`; the old text itself was not recovered.
- After (ledger): "Each episode's instructions are its own brief (`BRIEF` in its `task.py`: 5,156 to 6,710 characters ...). The commissioner's objective is one value of the commissioned episode's own vocabulary (`OBJECTIVES` in each `messages/read_from_parent.py`), chosen by the commissioner's model from an enum (in the head: `LITERATURE_OBJECTIVE`). The context has no yield table, time accounting or `current_report_update`, and `own_literature_outcomes` is the latest page of every tool outcome, record lookups included."
- In plain words: each literature episode got its own shorter instructions and lost the yield table and time accounting from its context, and the head now picks the child's objective from that child's own list of values.

### 2026-11-21 79d17240c, ecc05b1fa root/a101/sequence_homology_evidence/all_vs_all/messages/read_from_parent.py, internal_summary.py, final_to_parent.py
- Which message: down (a commission field moved from the parent to the child's own model) and up (the return).
- Trigger:
  - Commit messages: 79d17240c "all_vs_all: cluster is a tuning try (inflation and graph contrast chosen by the child model), commit_clustering grades the one clustering the head reads"; ecc05b1fa "all_vs_all child summary: drop the removed commission field 'inflations' (the head no longer sends it; the child's model tunes). Crashed the first goal run (KeyError) when the head commissioned all_vs_all."
  - Owner's words, `docs/plan/designs/all_vs_all_episode.md` ("2026-11-21 (later)"): "i'm not going to tune something that needs to be tuned for every single protein differently. that rescaling should be something the agent does" and "just let MCL be tuned by agent and figure out if we need to adjust scoring at all. if not, no worries"
  - Prompt not identified.
- What the run showed (same note): "MCL at inflation 1.4, 2.0 and 4.0: ONE cluster of all 30 sequences each time. ... The test is uninformative on this set". Then ecc05b1fa: "Crashed the first goal run (KeyError)".
- Before (read_from_parent.py):
  ```
  INFLATION_FORM = RecordForm({'inflation': Field('number', 'An inflation the clustering may use: one of ' + str(INFLATIONS))})
      'inflations': Field('list', 'The inflations the clustering may use (each of ' + str(INFLATIONS) + ', at least one)',
                          items=INFLATION_FORM),
      'graded_unit': Field('number', 'The credit of each established graded clustering (positive)'),
  ```
  Return: `'clusterings': Field('list', 'The graded clusterings, one per inflation', items=CLUSTERING_FORM)`
- After:
  ```
      'graded_unit': Field('number', 'The credit of the committed graded clustering (positive)'),
  ... (The clustering's tuning is the child's own model's choice.)
  ```
  Return: `'try_count': Field('integer', 'The tries of the clustering made')`, `'contrast': ChoiceField('text', 'The graph contrast of the committed clustering', CONTRASTS)`, `'clusterings': Field('list', 'The committed graded clustering (none until one is committed)', items=CLUSTERING_FORM)`
- In plain words: the child is no longer told which inflations to use; its own model tunes the clustering, and the parent receives one committed clustering with its tuning and the number of tries.

### 2026-11-21 f7ac6bc0a root/a101/sequence_homology_evidence/messages/final_to_parent.py, internal_summary.py, task.py
- Which message: up (the head's finding to the root) and go to go (the head's decision context).
- Trigger:
  - Commit message: "A101 head: the BV-BRC hits the naming never asked are reported as not asked, not as hits that carry no function. The naming (bvbrc_hit_metadata.name_hits) stops once the candidates settle; the head's finding called those hits unlabelled_hit_count ('carry no function')."
  - Prompt not identified.
- What the review showed (direct check in the commit): "not_asked_hit_count 100, no_product_hit_count 0 (was unlabelled_hit_count 100)".
- Before:
  ```
  'unlabelled_hit_count': Field('integer', 'The hits of database searches that carry no function and name no '
                                           'candidate'),
  ```
- After:
  ```
  'not_asked_hit_count': Field('integer', 'The hits of database searches whose function was not asked: the naming of the '
                                          'hits stopped once the candidates settled, so their function is unknown, not absent'),
  'no_product_hit_count': Field('integer', 'The hits of database searches whose function was asked and that carry no '
                                           'product: they name no candidate'),
  ```
- In plain words: one count that said 100 hits carry no function became two counts, which tell the receiver that those 100 were never asked.

### 2026-11-21 8dd320629 root/a105/experimental_activity_evidence/literature/task.py, strategy/task.py, strategy/web_search/task.py (`CHILD_DESCRIPTION`)
- Which message: down (what each literature parent's model is told about the child it can commission).
- Trigger:
  - Commit message: "A105: each literature level tells its model that the child below is where experiments get graded"
  - Prompt not identified.
- What the run showed (commit): "The second real head run sent the lead-finding task, but the literature episode read papers itself for all its units: its child was described only as an investigation of search approach."
- Before (literature/task.py): `'... can commission an investigation of which returned sources deserve examination. The sources handed to it are taken from the input list (the sources not yet consumed) and are consumed: they are not offered again.')`
- After (same text, then): `'This child is where published experiments get graded: below it the returned sources are measured against the claim, a selected source is examined as a page, and the page extracts each experiment it reports and writes its grading sheet row; the sheet states and the credit come back to you. Your own searches and reads earn no credit, and reading a source yourself does not grade it.')`
- In plain words: the parent's model is now told what its child does and what comes back from it, and that its own reading earns nothing.

### 2026-11-21 067a4d654 root/a105/experimental_activity_evidence/literature/task.py, strategy/task.py, strategy/messages/read_from_parent.py
- Which message: down (the items a literature parent hands to its strategy child).
- Trigger:
  - Commit message: "A105: strategy is given searches and passes searches, never papers. ... By the owner's ruling each episode has its role: literature offers its strategy child only the search responses it holds; strategy's list holds only search responses (given or produced by its own units); web_search works on their hits."
  - Prompt not identified.
- What the run showed (commit): "The fourth real head run failed at once: literature handed a paper it had fetched itself to strategy as a prior search, and web_search refuses anything that is not a search response."
- Before:
  ```
  input_list = [ref for ref in dict.fromkeys(items) if ref not in consumed]
  'prior_search_refs': Field('record_refs', 'The sources earlier searches returned, which the search approach may '
                             'build on'),
  ```
- After:
  ```
  # Only what the strategy child accepts is offered to it: its role is searches, so only provider search responses.
  input_list = [ref for ref in dict.fromkeys(items)
                if ref not in consumed and source_kind(records.get(ref)) == 'search_response']
  'prior_search_refs': Field('record_refs', 'The searches (provider search responses) earlier work returned, '
                             'which the search approach may build on'),
  ```
- In plain words: the strategy child is handed only search result lists, never a paper the parent fetched itself.

### 2026-11-23 6eacf363c root/a105/experimental_activity_evidence/messages/internal_summary.py, final_to_parent.py, and the same in literature/, strategy/, web_search/
- Which message: up (the finding each literature level passes up from its children).
- Trigger:
  - Commit message: "A105 finding: each level passes up the finding of the latest child return that changed the sheet, so a last child that found nothing no longer empties it"
  - Prompt not identified.
- What the run showed (commit): "Run 19: the head returned with the sheet state (one row, 12 results) but an empty finding, because every level copied the scores and features of its latest child only, and a child that changes nothing returns the sheet it was given and no finding."
- Before:
  ```
  'scores': children[-1]['report']['scores'] if children else [],
  'features': children[-1]['report']['features'] if children else [],
  ```
- After:
  ```
  # A child that changed nothing returns the sheet it was given and no finding, so the finding of the sheet as it
  # stands is the one of the latest child return that carries one (none before any child changed the sheet).
  'scores': next((child['report']['scores'] for child in reversed(children) if child['report']['features']), []),
  'features': next((child['report']['features'] for child in reversed(children) if child['report']['features']), []),
  ```
- In plain words: a parent no longer receives an empty finding just because its last child found nothing.

### 2026-11-23 bdd3af3b5 root/experimental_activity_evidence/literature/strategy/web_search/page/table/ and page/report/ (task.py, messages/internal_summary.py)
- Which message: go to go (what a reading leaf carries from one unit to the next after a refused form).
- Trigger:
  - Commit message: "A105 reading leaves: a refused form is an outcome of its unit; a further attempt is a unit the yield estimator sees"
  - Prompt not identified.
- What the run showed (commit): "Found in the real run root_a101_a105_06: one text was asked the same form 134 times, every answer refused for the same reason, until the run was stopped by hand. The fill of a form asked again inside its unit \"until one is accepted\", with no end and unseen by any estimator. Over four real runs 105 of 133 forms were accepted at the first attempt, 13 at the second or third, and 15 took 4 to 134 attempts: 70 percent of all form calls."
- Before (table/task.py):
  ```
  for experiment_type in arguments['experiment_types']:
      filled = await extraction_arguments(ctx.model, {**arguments, 'experiment_type': experiment_type}, text=TEXT, reading=READING)
  ...
  return method_request(summary['claim_predicate'], summary['table'], feedback, text=TEXT)
  'input_list': [] if extracted else [[parent['offset'], parent['offset'] + parent['limit']]]}
  ```
- After:
  ```
  return await extract_types(ctx.model, ctx.store, arguments, text=TEXT, reading=READING)
  ...
  return method_request(summary['claim_predicate'], summary['table'], feedback or summary['refused'] or None,
                        text=TEXT)
  'refused': refused_forms(extracted),
  'input_list': ([] if extracted and not refused_forms(extracted)
                 else [[parent['offset'], parent['offset'] + parent['limit']]])}
  ```
- In plain words: a refused form and its reason now go into the leaf's summary and are shown to its model in the next unit, instead of being re-asked out of sight inside one unit.

### 2026-11-25 253dbce67 root/messages/msg_to_child.py, root/messages/read_from_parent.py, root/sequence_homology_evidence/messages/read_from_parent.py
- Which message: down (the root's commission, and what the root passes to every head).
- Trigger:
  - Commit message: "The root starts with no proposed annotation: the field, the requirement and the propose-annotation command are deleted. The root's commission required exactly one proposed annotation (written so on 2026-11-19, commit d1b78591e) and every root run was fed one by hand. That inverted the workflow: the root finds the annotation, it is not handed one."
  - Owner's words in the commit: "The owner, 2026-11-25: \"IT MUST START WITH NO PROPOSED ANNOTATIONS AT ROOT\"; \"delete propose-annotation and never allow that filler again\"."
  - Prompt not identified.
- What the run showed: "every root run was fed one by hand" (commit).
- Before (root/messages/msg_to_child.py, A101):
  ```
  proposed = summary['proposed_annotation_ref']
      'proposed_annotation_ref': proposed,
      'proposed_annotation_refs': [proposed],
  return ChildMessage(objective='Establish what the sequence-homology evidence shows about the proposed '
                                'annotation of the assigned subject',
  ```
- After:
  ```
  return ChildMessage(objective='Find what the sequence-homology evidence shows the assigned subject to be',
  ```
  Docstring: "- the scope, as the root was given it; the root has no proposed annotation and passes none."
- In plain words: no head is handed a proposed annotation any more; the sequence-homology head is asked what the subject is, not whether a given name fits.

### 2026-11-26 e02ca6c4f root/messages/msg_to_child.py, root/task.py, root/sequence_homology_evidence/task.py
- Which message: down (the root's commission of the sequence-homology head) and go to go (what the protein arm's model is shown at each decision).
- Trigger:
  - Commit message: "The root chooses which feature record to send to an annotation arm; every model is shown only what its next decision reads" ... "protein arm: the working state, the list of held records and the reason tool they fed are gone; its model is shown the options, their forecasts, the candidates and what was done"
  - Owner's prompts, 2026-11-26 20:57 (claude, gene_annotation_episode): "the general rule for all episodes is only show what is needed to make the next decision. i'm not sure why you need that much information to make a decision on what to do next." and 20:59: "stop the current run. implement my first decision above regarding the root deciding what feature_record to send what child episode after"
- What the run showed: not recorded in the commit.
- Before (protein arm `decide` context):
  ```
  'selection': selection, 'initial_selection_sha256': summary['initial_selection_sha256'],
  'child_tool_info': selection['child_tool_info'],
  'assignment': {'evidence_ref_count': len(summary['evidence_refs']), 'constraints': summary['constraints'],
                 'context': summary['context']},
  'working_state': summary['working_state'], 'visible_record_refs': summary['held_record_refs'],
  'held_source_refs': summary['held_source_refs'],
  'credit_binding': summary['credit_binding'], 'candidates': summary['candidates'], 'tests': summary['tests'],
  'differentials': summary['differentials'], 'not_asked_hit_count': ..., 'no_product_hit_count': ...,
  'last_local_outcome': ..., 'child_reports': [counted(row) for row in summary['child_reports']],
  'handoff_refs': summary['handoff_refs'], 'data_products': summary['data_products'],
  ```
- After:
  ```
  'assignment': {'constraints': summary['constraints']}},
  'candidates': summary['candidates'],
  'child_reports': [reported(row) for row in summary['child_reports']],
  ```
  Root commission: `'evidence_refs': unique(summary['evidence_refs'], summary['received_record_refs'], summary['features']['custody'][feature_ref], earlier['record_refs'])` (one feature record and the head's earlier returns on it, in place of every feature record).
- In plain words: the head is sent one feature record with only its own earlier returns on that record, and its model's decision context lost about a dozen fields it did not choose by.

### 2026-11-27 02ba1462f root/**/messages/msg_to_child.py (130 episodes), episode_support/model_exchange/validity_fix.py
- Which message: down (who builds the commission, and where).
- Trigger:
  - Commit message: "Message building lives in each episode's messages folder, with the LLM called there. The owner, 2026-11-27: \"that message making needs to go in the appropriate place in the messages subfolder ... That does not belong to task. it's not a decision. it's message passing b/c building the message is part of the message passing design.\""
  - Owner's prompts, 2026-11-27 19:07 (claude, gene_annotation_episode): "some message passing needs models, so that is utter bullshit. I know this b/c I know that I wrote the literature episodes. I know there is a JSON form that is passed based on the request. I know that this form is filled out by an LLM!!!" and 19:17: "that message making needs to go in the appropriate place in the messages subfolder. DO YOU UNDERSTAND? That does not belong to task. it's not a decision. it's message passing b/c building the message is part of the message passing design. YOu have to decide what message to pass. Yes? That's pretty much the only design component of messages and it belongs in messages"
- What the review showed: in the owner's prompts above; the commit records no run.
- Before (protein arm msg_to_child.py docstring): "A commission is controlled data only: the model chooses among values this episode holds (``task.commission_fields``: ...), and this file builds the child's assignment, in the child's own form, from those choices and this episode's summary. The model writes no assignment, objective or message: the objective is this episode's own fixed text for the slot and the message is empty."
- After: "The task names the child; this file fills the commission's form (``commission_fields``: ...): a field the form leaves one value for is filled by code, the others by this episode's model (``filled_form``: asked, checked, and asked again for a valid form while it does not fit). ... the objective is this episode's own fixed text for the slot and the message is the filled form."
  New in the file: `FILLING = ('This episode has decided to commission its child. Fill the commission\'s form: what the child is asked to work on. settled holds the fields of the form that leave no choice; best_commission, when shown, is the commission this episode\'s credit ceiling for the step is of; ...')`
- In plain words: the task's decision now only names the child, and the commission is filled in the messages file, by code for fixed fields and by the sender's model for the rest.

### 2026-11-28 3aa9dafb2, then eff112c34 root/sequence_homology_evidence/messages/msg_to_child.py (`bvbrc_msa`)
- Which message: down (the alignment child's commission).
- Trigger:
  - 3aa9dafb2: "Owner, 2026-11-28: \"there is no per candidate\"; \"each alignment always takes all sequences. they are not candidate sequences\". ... the arm's model chooses only the search, until and resource. per_candidate and the candidate list are gone from the alignment's commission, plan, identity and texts."
  - eff112c34, 19 minutes later: "Owner, 2026-11-28: \"i was correcting your wording\"; \"an alignment takes all input sequences\". 3aa9dafb2 also removed the arm model's choice of candidates. Restored ... per_candidate stays removed everywhere in the alignment"
  - Prompt not identified.
- What the review showed: the owner's correction quoted in eff112c34.
- Before (ahead of 3aa9dafb2):
  ```
  'bvbrc_msa': ('query_ref', 'search_ref', 'candidates', 'per_candidate', 'resource_id', 'until'),
  'bvbrc_msa': 'The child aligns the target with sequences of the candidates named; code takes them from the held graded '
               'search (the hits with the highest values, per_candidate of each). ... per_candidate: how many sequences of each.
  ```
- Between (3aa9dafb2): `'bvbrc_msa': ('query_ref', 'search_ref', 'resource_id', 'until'),` and "code takes them, you choose none."
- After (eff112c34):
  ```
  'bvbrc_msa': ('query_ref', 'search_ref', 'candidates', 'resource_id', 'until'),
  'bvbrc_msa': 'The child aligns the target with all the distinct sequences of the candidates named, each in the group '
               'of its own hit\'s function name; code takes them from the held graded search, no number is chosen. '
               'search_ref: a held graded search of the query; candidates: two or more of the product names admitted '
               'from it (msa_options), exactly as shown.
  ```
- In plain words: the commission lost its number of sequences per candidate, lost the choice of candidates by mistake, and got the choice of candidates back.

### 2026-11-29 798386164, d19c8f816, 78786d904, 7c5c72296 root/task.py
- Which message: go to go (what the root's model is shown of its own past commissions and of what it can take next).
- Trigger:
  - 798386164: "The owner (2026-11-29): \"whenever there is a checklist of tasks that should only be done once, remove items from future lists presented to the LLM decision\"."
  - 78786d904: "The owner (2026-11-29): \"you just don't need them as choices anymore for actions\"; \"past is still a basis for future action\". The rows the last two commits removed are put back, with their commissions and credit"
  - 7c5c72296: "Root: what was done is shown apart from what can be taken (history, choices). The owner (2026-11-29): \"make two lists\"."
  - Prompt not identified.
- What the run showed (798386164): "Run 22 offered the protein arm again on the three feature records it had already ended on, forecast the repeat on the CDS above a first commission on the untouched peptide, and the root took it."
- Before (instructions): "Each such choice shows the feature call (`kind`, `strand`, `start`, `end`, `score`), `strongest_hit`, and how often that episode was commissioned on it (`commissions`) with its `credit` there. ... A feature call it was already commissioned on stays in the list as what it did there and cannot be taken again."
- After: "It is offered only on a feature call that names a protein and that it was not commissioned on yet." and "`history` is what was done, apart from the `choices`: each feature call the sequence homology episode was commissioned on, with how often (`commissions`) and its `credit` there, and each claim an episode was commissioned on, with how often. It is the basis for what to take next, not a list to take from."
  Code: `'history': history(summary),` beside the choices.
- In plain words: the root's model now gets two lists, what it already did with the credit it earned there and what it can still take, after one attempt dropped the done rows altogether.

### 2026-12-01 281bc3cc7 root/feature_calling/messages/final_to_parent.py, root/messages/read_from_child.py
- Which message: up (feature calling's return to the root).
- Trigger:
  - Commit message: "Feature calling returns remaining_max_potential; the root offers feature calling while a search or run is still to make"
  - Prompt not identified.
- What the run showed (commit): "The root kept commissioning feature calling after every search, cmscan and Prodigal run was made: its ledger forecast for a further commission stayed above the price while each commission re-ran Prodigal with no gain (87 times in 98 root steps of root_dna_32)."
- Before:
  ```
  facts = {'record_refs': list(summary['returned_refs']), 'held_readings': held_readings(summary)}
  ```
- After:
  ```
  'remaining_max_potential': Field('number', 'The largest max_potential of the searches and runs still to be made; 0 '
                                             'when every one is made', required=False),
  facts = {'record_refs': list(summary['returned_refs']), 'held_readings': held_readings(summary),
           'remaining_max_potential': summary['remaining_max_potential']}
  ```
- In plain words: the child now tells the root how much it can still earn, and the root stops offering it at 0.

### 2026-12-04 990491dce root/feature_calling/task.py; 2026-12-07 fe2272f55 root/task.py
- Which message: go to go (what the decision is shown of the scoring sheet).
- Trigger:
  - 990491dce: "Feature calling: the decision is shown the counts of the feature calls and those with rivals"
  - fe2272f55: "Root: the decision is shown the feature calls and the genome annotation as counts by type ... The choices stay whole; the owner approved this change of the root's task on 2026-12-07."
  - Prompt not identified.
- What the run showed: 990491dce: "Run 49: the decision request listed every feature call (1.8 MB for 5,034 calls, 3.5 MB for 9,728) and went over the model's limit of 1,048,576 input tokens. No option of the decision is about one call without a rival." fe2272f55: "A chromosome's decision listed every feature call three times (feature_calls, genome_annotation, choices) and was over the model's limit."
- Before (feature_calling `decide`):
  ```
  'feature_calls': [{'target_ref': finding['target_ref'], 'features': finding['features'],
                     'rival_rank': finding.get('rival_rank')} for finding in summary['target_findings']],
  ```
  Root: `'genome_annotation': summary['genome_annotation'],`
- After:
  ```
  'feature_calls': [feature_calls_view(finding) for finding in summary['target_findings']],
  # feature_calls_view: {'target_ref': ..., 'counts': counts,
  #   'with_rivals': [{'rank': rank, **feature} for rank, feature in enumerate(finding['features']) if feature['rivals']], ...}
  ```
  Root: `'genome_annotation': genome_annotation_view(summary),` returning `{'score': ..., 'organism_factor': ..., 'set_coherence': ..., 'counts': counts}` with per type `{'chosen': 0, 'annotated': 0, 'not_chosen': 0}`.
- In plain words: the decision gets counts by type and only the calls that have a rival, instead of every call listed in full.

---

## Other kinds of edit seen

Counted from commit subjects and bodies; each line is a kind not given a case above.

- A record list in a return is made "closed under naming" (records a returned record names are returned too): 4 (57a8b8aea, 44b55f054, dd58ad727, part of 66f6211e3).
- Instruction or description text corrected to match what the code does or the number shown beside it (when to hold, a forecast of which searches, what earns nothing, the head does nothing while a child runs, only an AlphaFold DB model has an accession): 7 (780bc79ef, 4c6228eaf, 7adfe873b, 924f4b30a, 13bcc8231, d8b6a1b19, bd4a581fe).
- Information added to what a child is sent so it can aim its work (the claim shown to strategy and web_search, candidate taxa passed down, the job rows of searches already made, the organism's records passed to feature calling): 4 (66f6211e3, 909fb22fa, 8e55767af, fedd062f4).
- Fields added to a head's return for the root to use (organisms and feature types of hits, family identifiers, identifier sources per candidate, the highest value of uncharacterized hits, strongest database hit, organism head's remaining max_potential): 7 (3f12f1fe8, 52bfcdc29, fc18ff3bd, 31c006401, c5f905a26, e02ca6c4f, 884f5d1db).
- The root's grouping of candidates sent down in the commission and the rescored groups read back: 3 (67fb2d5c6, 96d4c2d40, b722480b8).
- A second input beside the scope removed from the root's commission: 1 (a4bfee681).
- Lists of record references shown to a model as counts, and every refusal of a decision shown: 1 (e65a6c016).
- Children at work in flight kept in the summary and left out of the choices: 1 (aafb0b4e8).
- Refusal, rejection and feedback wording removed from model texts; the feedback parameter of a decision deleted: 2 (650cd69bb, 36989601b).
- An impossible answer given a validity row so the model repairs it, in the message file: 3 (843c92184, 81bfe1010, 5d29573d1).
- The model call that fills a scoring form moved from extraction into credit.py: 1 (786343c12).
- How the model is shown its answer form, at the provider: 4 (e8048476e, 27e0a8b68, 54a8f300e, c49fb006b).
- Words in model texts renamed or numbers taken out at the owner's order ("max_potential"; settings named, not stated as numbers): 2 (560e6dd28, 55d74511c).
