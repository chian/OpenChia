LESSON = {
    "topic": "A model layer: the cells that hold only under a supplied noise model (a variance, its standard "
             "uncertainty, a likelihood of a direction and its bounded index) are made by a separate call and saved as "
             "a second sheet over a saved descriptive sheet, which stays exactly as it was; the request names a sheet, "
             "a model source and the quotations that support it, never a number; a missing model is a recorded state; "
             "the binding, kinetic and interaction layers, and the two kinds of evidence's copies, vary",
    "use_when": "adding statistical cells to a result already read and calculated from a document, when the noise model "
                "they need is a separate document that may be missing, stated as unknown, or supplied later, and the "
                "descriptive result must stay usable and unchanged whatever happens to the model; deciding what such a "
                "layer hands up to the Episode that asked, and whether a grader may take its cells",
    "files": ("task.py", "messages/final_to_parent.py"),
    "with": ("kinetic_model_population_schema", "kinetic_model_cells_schema"),
    "says": (
        "Point. Cells that need a model the document must supply are not made by the call that reads and calculates "
        "the descriptive sheet. A second call takes that saved sheet, reads the model from a source the Episode names, "
        "runs the same calculator with the model as one more input, and saves a new sheet that carries the descriptive "
        "result unchanged beside the model cells. So the descriptive result is the same whether or not a model "
        "arrives; a model that is wrong is refused and never changes the native result; and a model that is not there "
        "is a state, not a gap: the sheet is still saved, the model cells are empty, each with its reason, and the "
        "words about the model read not_supplied. The binding store's comment gives the reason: a missing selected "
        "input establishes no claim about the publication, only that nothing was supplied to this call.\n"
        "The path, the same in the three layers.\n"
        "- The request form (<layer>_population_schema) is closed and has three fields: source_ref, the saved sheet to "
        "build on; model_source_ref, the source that holds the model, or null; model_witnesses, quotations in the "
        "closed form of the assay readers (a place in a received source and the words there). It has no field for a "
        "covariance, a variance status, an owner or a parameter kind (the binding form's docstring: no numerical model "
        "operands are tool arguments); those are read from the model source's bytes by the reader, against keys the "
        "saved sheet gives. A model source with no quotation refuses. What a quotation verifies is custody: the kinetic "
        "instruction says an exact quotation verifies custody, not that the statistical model applies, which stays the "
        "Episode's judgment.\n"
        "- populate requires the saved sheet, the model source and every quoted source to lie within the Episode's "
        "scope (the experimental_activity copies also require each to be among the sources it received), re-finds "
        "each quotation in the retained bytes, reads the model "
        "(the reader lesson that leads on), runs the calculator, and saves in one transaction a source record whose "
        "parents are the saved sheet, the model source, the quoted sources and their parents; the same content saved "
        "again makes no new record and the outcome lists as changed only what is new.\n"
        "- The cells. A covariance whose status is estimated gives the variance and the standard uncertainty but never "
        "the likelihood or the index; those need the covariance known, a normal model on the log scale and a positive "
        "variance. An empty cell names the first prerequisite it lacks, so a consumer sees which statement is missing "
        "and the instructions shown with the kinetic and interaction layers say not to repair an empty cell by assuming "
        "independence or by treating a printed limit as a point. Each cell carries its formula code, its origin (the index is proposed in "
        "the binding and kinetic layers), what it rests on (conditional_on in the binding and kinetic layers; the "
        "interaction rows carry their qualifications instead), no threshold and no credit. The variance, the ratio and the "
        "index of one comparison are one contribution in several forms.\n"
        "- Reading back recomputes nothing and opens no source for a number: it checks that the saved sheet still "
        "rests on what it was built on and that the native cells are untouched.\n"
        "- What a parent receives is a closed row per sheet and cell, every field present: value, status, reason, the "
        "words about the model with not_supplied for an absent one, and references. The covariance itself is not in "
        "any row; it stays with the saved sheet (the binding row schema's docstring: host-only).\n"
        "- The grading binder registers each layer's row schema, but none of the variance, uncertainty, ratio or index "
        "cells is routed to a quantity kind: the kinetic layer is routed to activity_rate and the interaction layer to "
        "ligand_binding with no quantity named, and of the binding layer only log_parameter_contrast, the descriptive "
        "contrast it carries, is routed (to log_binding_parameter_ratio). A grader never takes these cells as the "
        "measured effect of an experiment; the kinetic instruction says they describe precision and evidence and do not "
        "establish annotation credit.\n"
        "Variation between the layers.\n"
        "- Kinetic (LiteratureKineticModelRepository, the plainest; a LiteratureRateRepository over the native kinetic "
        "store). Its calculator is the native one, populate_kinetic_contrast(inputs, model), with nine cells: the first "
        "five are the native sheet's and are carried unchanged, the last four (ALL_COMPONENTS[5:]) are this layer's. "
        "Which of the four come back is read from the Episode's assignment (requested_kinetic_model_components, all four "
        "when absent) and saved in the request, so the filling model cannot widen or narrow it. Quotations without a "
        "model source refuse; the model's artifact reference must be the hash of its bytes; each quotation is saved as a "
        "reference record of its own (literature_result, labelled as model interpretation support, anchored to the "
        "quoted span). Reading back checks the first five cells and every other field of the calculation against the "
        "native sheet, the model's locator against the whole original artifact, its keys and status, runs the closed "
        "model validator again without recalculating, and checks each model cell's unit, origin, relation, conditions, "
        "finiteness and reason, then the rows against the schema (literature_kinetic_model_saved_mismatch). Rows give "
        "the locations of the quotations and of the whole model source (never the quoted words), and withhold the "
        "estimates' own uncertainty values (not_requested). An approximate estimate gives no likelihood "
        "(approximate_parameter_model_unsupported); a censored estimate gives no contrast at all.\n"
        "- Binding (LiteratureBindingModelRepository, a subclass of the native binding store). Its own calculator, "
        "populate_binding_model, first rebuilds the descriptive binding sheet and refuses it unless identical, and gives "
        "five cells, the first being the descriptive log contrast carried with its relation when it is a printed limit; "
        "the saved payload keeps the whole binding sheet beside the model sheet, and reading back refuses unless it is "
        "still what the binding store holds (literature_binding_model_source_mismatch). The store does not read the "
        "assignment: the cells handed up are those its caller names to project_cells (all five by default), and the "
        "saved request holds no tool, scope or assignment. Quotations are kept inside the payload, not as reference records of their own; quotations named without "
        "a model source are not refused; the store adds no hash check of its own on the model bytes. The original "
        "sources behind the saved sheet need only be in scope and be source records, not received again; the code's "
        "comment says why: requiring that would turn copying the saved numerical operands into a hidden re-acquisition "
        "of an earlier investigation. Rows carry the source's uncertainty basis and least experiment count as it "
        "reported them, the conditions each value rests on, and confidence_bound and parameter_identification_bound "
        "typed null. One estimate that is a printed limit still gets a likelihood when the model says the limit is a "
        "threshold on the noisy estimate (the likelihood lesson).\n"
        "- Interaction (LiteratureBindingInteractionModelRepository). Four cells over the native eight: c' C c with "
        "c = (-1, 1, 1, -1), its square root, S = e|e| / (2V) and tanh(S / 2). The model is parsed only when the native "
        "sheet has a calculation; otherwise the model source is kept as custody, nothing of it is parsed, and rows say "
        "supplied_native_inputs_unavailable. As in the kinetic layer, which cells come back is read from the assignment "
        "(requested_binding_interaction_model_components) and saved in the request, quotations without a model source "
        "refuse, the model's artifact reference must be the hash of its bytes, and each quotation is saved as a "
        "reference record of its own. A source-defined reporting event must be among the quotations "
        "(binding_interaction_reporting_event_witness_required); quoted artifacts are hashed too, and reading back checks "
        "each quotation lies within its artifact. Each empty cell names the first prerequisite it lacks in a fixed order, "
        "which reading back checks: a reason from the native sheet's relationships first; for the variance and its "
        "uncertainty then observation_model_missing, covariance_status_unknown; for the ratio and index the log "
        "interaction's own reason (censored_joint_likelihood_unimplemented for a printed limit) comes before those two, "
        "then covariance_estimated_not_known, normal_log_observation_model_unspecified, zero_interaction_variance. A "
        "native reason that is only arithmetic (opposing_reported_limits, numerical_representation_range) does not "
        "empty the variance (the code's comment: arithmetic-domain failures do not become relationship gates). Rows "
        "carry a closed list of qualifications that travel with the numbers (dependent_representations, "
        "physical_owners_do_not_establish_independence, and others), and withhold the four estimates' own numbers "
        "(not_requested).\n"
        "- A rounded endpoint is the clearest adjustment. The binding and kinetic layers refuse an index that would "
        "round to exactly 1 or -1, or to 0 for a nonzero ratio (numerical_model_range) and keep the ratio; the binding "
        "comment: a rounded endpoint is not exact certainty, and nonzero information cannot disappear into an exact "
        "zero. The interaction layer keeps an index of exactly 1 or -1, even when S overflows the float (its comment: "
        "numerical saturation, not certainty), and attaches signed_index_rounded_endpoint_not_certainty to the row; it "
        "refuses only a false zero. A designer whose rows carry qualifications with every number can keep the endpoint "
        "and say what it is, as the interaction layer does; where rows carry none, refuse it. A variance outside the "
        "float range empties all four model cells of the binding layer (numerical_model_range); the kinetic and "
        "interaction layers empty only the variance cell and still work the rest from the exact variance (the "
        "interaction comment: a variance outside binary64 can still have a representable square root).\n"
        "- Exactness: the variance and the ratio are worked exactly before they become floats, in 2200-digit decimals "
        "in the binding calculator and in fractions in the kinetic and interaction calculators (the kinetic square "
        "root in 80-digit decimals).\n"
        "Variation between the two kinds of evidence. The evolutionary_history copies leave custody to the store the "
        "Episode is given. The experimental_activity copies keep it themselves: a run id checked on every call "
        "(literature_run_mismatch), a required operation key, two ledgers named for the layer (operations and "
        "received), the same key with the same work returning the saved outcome after the sheet is read back and its "
        "sources checked again, other work under the key refused (operation_key_reused_for_different_work), the "
        "operation row written in the sheet's transaction, and project_cells refusing a sheet not among those the caller "
        "was handed (literature_sheet_not_received). Within those copies the binding layer signs only the arguments "
        "with the scope and its read does not consult the operation row; the kinetic and interaction layers sign the "
        "whole request (run, Episode, key, tool, arguments, scope, assignment, requested cells) and their read refuses "
        "a sheet whose operation row is missing or differs, even if the sheet itself is intact.\n"
        "Fixed numbers: five, four and four model cells are the split between what the native sheet holds and what "
        "needs a model; the 4, the coefficients and the 2 in tanh(S / 2) are the structure of the contrast and of the "
        "identity between ratio and index; 2200 and 80 digits, the root finder's tolerances and its 2048-step guard make "
        "the arithmetic exact and finite; provider and version strings are labels. None takes a decision from an Episode."
    ),
    "seen_in": (
        ("literature/evolutionary_history_evidence_literature_kinetic_model_storage.py",
         "populate (assignment-chosen cells, hash of the model bytes, quotations saved as reference records), _read (the "
         "first five cells against the native sheet, the model validator again, each cell's fields) and _project_saved "
         "(locations, not quoted words; uncertainty values not_requested)"),
        ("literature/experimental_activity_evidence_literature_kinetic_model_storage.py",
         "the same layer keeping its own custody: OPERATIONS and RECEIVED, the run check, the whole request as the "
         "signature, the operation row checked on read, permitted_record_refs"),
        ("literature/evolutionary_history_evidence_literature_binding_model_storage.py",
         "a subclass of the native binding store: the binding sheet kept whole in the payload and compared on read, "
         "_provenance and its comment on re-acquisition, cells chosen at projection, _model_metadata and its comment on "
         "a missing input, binding_model_cells_schema (host-only covariance)"),
        ("literature/experimental_activity_evidence_literature_binding_model_storage.py",
         "the same binding layer keeping its own custody: arguments with scope as the signature, replay rechecking "
         "received and scoped sources, no operation row checked on read, permitted_record_refs"),
        ("literature/evolutionary_history_evidence_literature_binding_models.py",
         "populate_binding_model: the five cells, the rebuild of the descriptive sheet, the order of reasons, the refused "
         "rounded endpoint and its comment"),
        ("literature/experimental_activity_evidence_literature_binding_models.py",
         "the same calculator for the other kind of evidence; the same code"),
        ("literature/evolutionary_history_evidence_literature_binding_interaction_model_storage.py",
         "the model parsed only when the native sheet has a calculation, the reporting event among the quotations, the "
         "fixed order of reasons and the saturated index with its qualification, checked on read"),
        ("literature/experimental_activity_evidence_literature_binding_interaction_model_storage.py",
         "the same interaction layer keeping its own custody, as the kinetic copy does"),
        ("literature/evolutionary_history_evidence_literature_binding_interaction_calculations.py",
         "populate_binding_interaction: the four model cells and the comment on numerical saturation"),
        ("literature/evolutionary_history_evidence_literature_kinetic_calculations.py",
         "populate_kinetic_contrast: the nine cells, the prerequisites of the last four and the refused rounded endpoint"),
        ("literature/evolutionary_history_evidence_literature_assay_grading_inputs.py",
         "the row schemas of the three layers registered, and the routes that name no quantity kind for any model cell"),
        ("literature/literature_kinetic_model_prompt.py",
         "the instruction shown with the kinetic layer: custody is not applicability; precision and evidence, not credit"),
        ("literature/literature_binding_interaction_model_prompt.py",
         "the instruction shown with the interaction layer"),
        ("literature/literature_binding_prompt.py",
         "BINDING_MODEL_TASK, the instruction shown with the binding layer"),
        ("literature/literature_task_families.py",
         "the rows literature_binding_model_cells, literature_kinetic_model_cells and "
         "literature_binding_interaction_model_cells: each layer's store with the instruction shown, the assignment key "
         "that names the requested cells and the tool that populates it"),
    ),
    "leads_to": (
        ("literature/lessons/evolutionary_history_evidence_literature_binding_model_inputs/read_binding_model/a_supplied_noise_model_is_read_from_retained_bytes_exactly_and_only_for_the_estimates_it_names.py",
         "the reader each layer calls, and how the three readers vary"),
        ("literature/lessons/experimental_activity_evidence_literature_binding_models/populate_binding_model/a_likelihood_ratio_only_under_a_declared_model_and_a_supplied_covariance.py",
         "the likelihood and its index, which the three layers compute in the same way"),
        ("literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py",
         "which measurements a covariance may be about"),
        ("literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py",
         "the store of a family of measurement that these layers are built on"),
        ("literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py",
         "when custody is left to the store the Episode is given, and when the store keeps ledgers itself"),
        ("literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py",
         "what makes two calls the same work and how deep a read goes, the choice on which the layers' signatures differ"),
        ("literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py",
         "the request form with no field for a number, of which the layers' request is a case"),
        ("literature/lessons/experimental_activity_evidence_literature_amount_calculations/populate_amount_components/the_uncertainty_of_a_difference_and_of_a_ratio_of_two_amounts_comes_from_their_full_covariance_and_is_empty_without_one.py",
         "the other design: the covariance comes with the family's own read inputs and a derived number's variance is "
         "propagated within the same sheet, with no separate layer"),
    ),
}
