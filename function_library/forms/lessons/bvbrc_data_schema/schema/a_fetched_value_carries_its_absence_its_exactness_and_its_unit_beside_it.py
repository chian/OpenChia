LESSON = {
    "topic": "A fetched value carries beside it how it is present, how sure its count is, its unit and why it is absent, "
    "in closed vocabularies, so nothing is guessed and nothing is silently dropped",
    "use_when": "designing the record of values read from an outside source (rows, cells, counts, measurements) where "
    "a missing value, an inexact count, an unknown unit or a value read out of text must stay distinguishable from "
    "a real zero or a real number, for whoever decides on the value later",
    "files": ("task.py", "messages/final_to_parent.py"),
    "says": (
        "In these shapes a value is never a bare number or string. (1) A cell read from a native row says "
        "how it was present (present, absent, null, unselected), its shape (scalar, array, object, absent, null), "
        "its status (valid, invalid, unrepresentable, missing, unselected) and whether it matches the field's declared "
        "schema (match, observed_exception, mismatch, not_evaluated); its content is a list of atoms, each of a kind "
        "(string, number, boolean, null) with the number's original text kept beside it (number_lexeme), so what the "
        "source wrote can be told from what a program parsed it to. (2) A numeric cell carries its status "
        "(reported, parsed_numeric_text, missing, unselected, invalid, incompatible, not_measured), a reason from the "
        "closed list of reasons a value is unavailable, a unit code or null, whether the unit comes from the field's "
        "definition, was supplied or is unknown, the denominator and whether it is native, supplied or unknown, "
        "and its origin (native_reported, derived_from_native_text, unavailable) with the cells that give its "
        "uncertainty. A value whose unit is unknown says so rather than being given a unit. (3) A count says "
        "how exact it is (exact, provider_reported, inexact, unknown), whether it is available and, if not, the "
        "reason; a page says whether its response is complete and whether it covers the whole population, a subset "
        "or an unknown share of it, and where the next page would start and on what basis. (4) A relationship "
        "that could not be made is a status with a reason (a join is joined, missing_key, missing_record, "
        "type_mismatch, conflict and so on), not an absent row. (5) Every sheet keeps the issues found while reading, "
        "each with a code, the phase it arose in (transport, format, field, population, join, projection), the "
        "row and field it concerns, and where in the native response it lies.\n\n"
        "Why: the shapes are closed and every property is required, so the producer has to say each of these "
        "things each time, and the reader that decides on a value can see what kind of absence or approximation it "
        "stands on. Where a value is missing the form holds the reason, not a default. Use this where the receiver "
        "of values will act on them (a count that is only provider_reported is not a count that is exact; a value "
        "with an unknown unit cannot be compared with one that has a unit); it is more to carry than a table of "
        "values. When the source is certain, small and "
        "unit-free, a plain closed record is enough.\n\n"
        "What is checked is shape only: that a status is one of the words, not that a cell with status valid has "
        "an atom. Whether the pieces agree is checked by the reader that built them. No number here is fixed "
        "that takes a decision from an Episode; the vocabularies are the words the readers use."
    ),
    "seen_in": (
        ("readers/bvbrc_data_readers.py", "cells, numeric cells, counts and issues are built here from the "
         "retained response; an issue code of schema_observed_variant is raised for a native variant that is kept, "
         "not refused"),
        ("readers/bvbrc_data_feature_sequences.py", "join statuses and reasons, with the md5 and length agreement "
         "left null when it cannot be decided"),
        ("readers/bvbrc_data_molecular.py", "links and metadata with status matched, missing or conflict, and the "
         "supplied units"),
        ("calculations/bvbrc_data_calculators.py", "fractions carry a reason when the denominator is not "
         "available"),
    ),
    "leads_to": (
        ("forms/lessons/bvbrc_data_schema/schema/the_shapes_of_a_fetched_result_layered_from_request_to_what_a_receiver_is_handed.py",
         "where these cells sit in the whole path from request to receiver"),
    ),
}
