LESSON = {
    "topic": "A binary database built by one run is used by another only with a declared producer contract and a "
    "binding to the sources it was built from",
    "use_when": "a run takes in a native binary file made by an earlier run (an index or database whose layout "
    "depends on the machine that wrote it) and the form has to say what produced it and from which sequences, "
    "instead of guessing the layout from the file",
    "files": ("task.py",),
    "says": (
        "The job has an 'input_metadata' block that is empty for every program except makehmmerdb (which makes "
        "an FM database) and hmmerfm-exactmatch (which searches one); any other program with something in it is "
        "refused ('metadata_only_for_fm'). The block may hold only two keys. 'producer_contract' states what the "
        "database's writer was: the format name 'hmmer_fm_3_4', engine version '3.4', a byte order (little or "
        "big) and the widths in bytes of its unsigned 8-, 16-, 32- and 64-bit integers and signed 32-bit "
        "integer (1, 2, 4, 8, 4, each an integer); it is required for hmmerfm-exactmatch and optional for "
        "makehmmerdb. 'source_binding' says which database occurrence this is, which producing attempt made it "
        "and, as two lists of equal non-zero length, the occurrence ids and the sha-256 digests of the source "
        "sequence files it was built from. Both are closed objects: exactly their fields, text with no null, "
        "carriage-return or line-feed character, digests of 64 hex characters. The form only checks the shape and the fixed values; it reads "
        "no file. The comparisons that need the machine and the files come later in the driver's preflight "
        "of a search: the producer contract's byte order and widths must equal the ABI that the driver "
        "observes on the machine ('Observe the producer's C ABI; never infer an imported database's ABI'), "
        "and the binding's digests must equal, in order, the digests of the declared source_sequences operands; "
        "a mismatch is reported as a failure of the run's preflight before the program is started. The point to take: "
        "when a run's input is a native binary whose layout depends on the writer, make the writer's "
        "layout part of the request as controlled data, check its form here, and compare it with what is "
        "observed at the place of the run, so a database is never read under an assumption about how it was written. "
        "Each fixed value (the integer widths, the engine version, the two byte orders) describes the one "
        "format the form is for and takes nothing from an Episode."
    ),
    "shows": (
        "from function_library.forms.native_hmmer_preparation_contracts import _validate_metadata\n"
        "\n"
        "contract = {'format': 'hmmer_fm_3_4', 'engine_version': '3.4', 'byte_order': 'little', 'uint8_bytes': 1,\n"
        "            'uint16_bytes': 2, 'uint32_bytes': 4, 'uint64_bytes': 8, 'int32_bytes': 4}\n"
        "_validate_metadata({'program': 'hmmerfm-exactmatch', 'input_metadata': {'producer_contract': contract}})\n"
        "for program, metadata, code in (('hmmerfm-exactmatch', {}, 'fm_producer_contract_required'),\n"
        "                                ('hmmpress', {'producer_contract': contract}, 'metadata_only_for_fm'),\n"
        "                                ('hmmerfm-exactmatch', {'producer_contract': {**contract, 'uint32_bytes': 8}},\n"
        "                                 'incompatible_fm_producer_contract')):\n"
        "    try:\n"
        "        _validate_metadata({'program': program, 'input_metadata': metadata})\n"
        "    except ValueError as error:\n"
        "        assert str(error) == 'native_hmmer_preparation_' + code"
    ),
    "runs": "python",
    "seen_in": (
        ("tools/native_hmmer_preparation_driver.py", "the preflight of a search compares the producer contract with "
         "the ABI observed by native_abi and the source digests with the declared source operands, and records a "
         "failure with its reason before any native work"),
        ("forms/native_hmmer_preparation_job_schema.py", "the same two blocks as a schema, with the producer contract "
         "required for hmmerfm-exactmatch"),
    ),
    "leads_to": (
        ("forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py",
         "the whole form this block is part of"),
    ),
}
