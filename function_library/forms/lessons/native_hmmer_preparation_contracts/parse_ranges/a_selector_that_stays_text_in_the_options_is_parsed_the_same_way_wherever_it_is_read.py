LESSON = {
    "topic": "A selector that has to stay as the caller wrote it is checked and parsed by one function, wherever it "
    "is read",
    "use_when": "an option's value is selected data that is part of what was asked (a list of coordinate ranges to "
    "mask), so that it cannot be compiled from typed values and is kept as text in the options, yet the form, the "
    "checks before the run and the checks of the result all need its parts",
    "files": ("task.py",),
    "says": (
        "The file's docstring says that paths and native mode selectors are compiled from typed operands and that "
        "the alimask range selector is the documented exception: its value is data the caller selected, so it "
        "stays verbatim in the options. parse_ranges(text) is then the one reading of it. It splits on commas, requires from "
        "one to one hundred occurrences, each of the form 'start-end' or 'start..end', with whole numbers, "
        "1 <= start <= end <= 2147483647, and returns a list of (start, end) pairs; each fault has its own code "
        "(capacity, syntax, bounds). The form calls it once, when it checks the options of an alimask job (so a "
        "malformed selector is refused before any run); the preflight of an alignment-to-model run calls it on the recorded settings "
        "to refuse a range that ends beyond the last column of the alignment; and the check of a finished run "
        "calls it on the selector asked for, to confirm that a range the run reported refusing was one that was "
        "asked for. One parser for all three means that what was accepted, what is checked against the data and "
        "what is compared with the report are the same list. Use this design when a value cannot be derived but "
        "must be checked and compared more than once: keep it as asked, and give it one reader. The "
        "numbers are the form's limits: 100 is what the function's docstring calls the real number of "
        "slots, and 2147483647 is the largest 32-bit integer; neither takes a "
        "choice from an Episode, because a range list longer than the program's slots, or a coordinate past "
        "the integer, cannot be run."
    ),
    "shows": (
        "from function_library.forms import native_hmmer_preparation_contracts as contracts\n"
        "\n"
        "assert contracts.parse_ranges('1-5,7..9') == [(1, 5), (7, 9)]\n"
        "for text, code in (('5-1', 'alimask_range_bounds'), ('a-3', 'alimask_range_syntax'),\n"
        "                   (','.join(['1-2'] * 101), 'alimask_range_capacity')):\n"
        "    try:\n"
        "        contracts.parse_ranges(text)\n"
        "    except ValueError as error:\n"
        "        assert str(error) == 'native_hmmer_preparation_' + code"
    ),
    "runs": "python",
    "seen_in": (
        ("forms/native_hmmer_preparation_contracts.py", "native_options calls it on the range option that the mode "
         "names, the one place where a malformed selector is refused"),
        ("tools/native_hmmer_preparation_driver.py", "the alimask preflight (alignment-to-model mode) parses the recorded selector and "
         "refuses a range that ends past the alignment's last column"),
        ("acquisition/native_hmmer_preparation_acquisition.py", "the check of a recorded preflight refusal confirms "
         "that the refused range is one of the ranges that were asked for"),
    ),
}
