LESSON = {'topic': 'The outside program is named by the digest of its bytes, taken again at every run, and a derived '
          'index is a disposable cache named by everything that made its bytes and checked again on reuse',
 'use_when': "configuring an outside program for an Episode's tool and recording which program actually ran; "
             "a step builds a large derived file from a run's inputs (an index of reference sequences, a "
             'database, a compiled table) that a later run over the same inputs could reuse; naming a cache '
             'entry so that a different program, option or input can never reach it, and keeping a cache '
             'beside a run without letting it change or stand in for the evidence',
 'files': ('task.py',),
 'says': 'Name a program by the digest of its bytes and a derived file by the digest of everything that made '
         'its bytes, so that nothing else can stand in for either: a replaced program is what the run says '
         'it ran, and a cached index built by another program, from other references or with other index '
         'options is never found.\n'
         'The program. local_configuration(executable, cpu, cache_dir, job_limits) returns the plain record '
         'of how the program is set up: its resolved path (or None), the thread count, the resource limits '
         'as the job policy states them, the cache directory resolved to an absolute path (or None), the '
         "sha256 of the executable's bytes when the path is a file (file_digest), and the adapter's version. "
         "A thread count not given comes from the [local_tools] table of the configuration's defaults.toml; "
         "any thread count is checked when it is set to be an integer the program's C interface takes (1 to "
         '2147483647), so a wrong value is refused at configuration and not in the middle of a run. Nothing '
         'is downloaded or searched for: a program the caller did not name stays None, and run_mapping '
         "refuses to run with 'minimap2_not_configured' rather than use a substitute. run_mapping does not "
         'trust the digest recorded at configuration: it digests the executable again at the start of every '
         'run, records that digest in the result, and puts that same digest into the cache key. The thread '
         "count, the limits and the cache directory are the caller's settings; an Episode does not raise "
         "them from a tool's arguments.\n"
         "The index. run_mapping builds the program's reference index in the run's own directory, but first "
         'looks in the cache directory the caller bound (with none bound it raises '
         "'native_mapping_cache_directory_unbound' rather than quietly going without). An entry is two files "
         "named by one key: the index (key.mmi) and a manifest (key.json) holding the key's basis, the "
         "index's digest, the command that built it, when, and what the build printed on both output "
         "streams. The key is the sha256 of the canonical text of everything that makes the index's bytes: "
         "the adapter's version, the executable's digest taken now, the program's own version text, the "
         'digest of the staged references.fasta (whose headers are the stable subject ids, so a change of '
         'sequence or of name is a different key), the preset, and the options that shape an index (k-mer '
         'size, window, homopolymer compression). Options that only change mapping (secondary output, how '
         'many secondary placements, the seed) and the thread count are not in the key: they cannot change '
         'the index, and putting them in would pretend they do.\n'
         "A hit is used only if the manifest's basis equals the one just computed, its saved output is valid "
         "base64, and the index copied into the run's directory has the digest the manifest holds. The saved "
         "output of the original build is then written into the run's directory as index.stdout and "
         "index.stderr, so a run that reused an index still holds what the build said, and the result's "
         "index section says cache_key, reused True, and the original build's command, time and digest; the "
         "index step's local job is recorded only when the index was built. An entry that is missing a file, "
         'torn, unreadable or incomplete (an OSError, a ValueError or a missing key while it is read) or '
         'whose copy has another digest is passed over and the index is built again in the same call: a '
         'damaged cache costs time and never the result. The scratch budget is checked before and after the '
         'copy, and again around writing the saved output, and a refusal there is not passed over: it raises '
         "'local_job_resource_limit' with phase 'local_preflight' and the call ends without building.\n"
         'A new entry is published whole: each file is written under a temporary name inside the cache '
         'directory and renamed over its final name, the index first and the manifest after. Two runs '
         'building the same entry at once each do the same local derivation, and since reuse checks the '
         'digest of the copied bytes, a pair torn between the two renames is only an entry that will not be '
         'used.\n'
         "Why it is built so, from the module's docstring and comments: the index is a disposable "
         "operational cache bound to the actual input bytes, the index options and the executable's bytes, "
         'not an independent scientific result, so a torn or missing entry does not invalidate evidence. The '
         'index file is not among the files the tool saves with the result; what is kept of it is its '
         'cache_key, whether it was reused and its digest.\n'
         'When this fits: the same references are mapped against again and again and the derived file is a '
         'pure function of things you can name and digest.\n'
         'Fixed numbers: files are digested in chunks of 1 MiB, a read size that takes no decision from an '
         "Episode; the range 1 to 2147483647 is the program's interface (its C int), not a quality threshold "
         "or a budget of work; the key's contents are what makes the bytes, not a setting.",
 'with': ('local_configuration', 'file_digest'),
 'seen_in': (('readers/read_mapping.py',
              'local_configuration and file_digest record the program by its bytes; run_mapping digests it '
              'again, builds key_basis, checks a hit by the digest of the copied bytes, publishes the two '
              'files by a temporary name and a rename, and rebuilds when reading the entry fails'),
             ('records/read_mapping_values.py',
              "native_integer and NATIVE_INT_MAX: the check of the thread count against the program's "
              'interface'),
             ('jobs/sequence_homology_evidence_local_jobs.py',
              'LocalJobPolicy.from_config gives the limits that are recorded; check_scratch_budget is asked '
              'before and after the cached index is copied in'),
             ('tools/sequence_homology_evidence_tools.py',
              'the tool builds minimap2_configuration with local_configuration, stages references.fasta with '
              'stable subject ids as headers, and hands run_mapping a copy of the configuration with the '
              "cache directory; _publish_mapping saves no index file and keeps only the index's cache_key, "
              'reused and index_sha256')),
 'leads_to': (('readers/lessons/read_mapping/run_mapping/staged_inputs_in_and_a_directory_of_everything_the_mapping_made_out.py',
               "The whole path from the Episode's request to what it is shown, of which building or reusing "
               'the index is one step.'),
              ('jobs/lessons/sequence_homology_evidence_local_jobs/LocalJobPolicy/the_limits_are_the_callers_memory_and_scratch_and_a_variation_decides_whether_a_missing_one_is_filled.py',
               'How the scratch budget checked before and after the cached index is copied in is measured, '
               'and why a refusal there is the same resource-limit code a running job gives.'),
              ('records/lessons/read_mapping_values/settings/the_options_given_to_an_outside_program_are_checked_against_one_table_of_its_own_ranges_and_passed_on_as_given_with_its_own_effects_said.py',
               "How each numeric option is checked against one table of the program's own ranges, and the "
               'thread count by the same integer check, each refused by field and range and never narrowed, '
               'and which options shape the index and so its cached name.'))}
