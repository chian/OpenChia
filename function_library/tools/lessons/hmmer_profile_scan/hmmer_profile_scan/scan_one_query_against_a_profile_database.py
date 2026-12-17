LESSON = {'topic': 'One profile scan as one unit: run, fetch, grade, keep',
 'use_when': 'an Episode must find which protein families (profiles) match one of its protein sequences, by running '
             "a profile search on a local resource and keeping only what the program's own texts graded, with the "
             'families and their matched domains as records',
 'says': 'hmmer_profile_scan(ctx, *, query_ref, database, resource_id, executable_directory, manifest_path) is one '
         "step of a go: it runs hmmscan of one protein query against the manifest's profile database on a local "
         'resource, grades the report and the two tables with the HMMER grader, and in one store transaction keeps '
         'the grading, the source, one family reference for each matched profile, one profile_match observation for '
         'each matched domain and a labelled data product for each graded text. It gives back a completed outcome '
         'listing each matched family with its accession, name, observations and domains (score in bits, E-value, '
         'fraction of the profile paired, match strength); a scan that matched nothing is completed with no family. '
         'Grading follows the fetch inside the unit and is never a choice. Whatever fails after a passed check comes '
         "back as a 'failed' outcome with a code and retryable false (the resource's refusal, a non-zero exit with "
         'the last 2000 characters of stderr kept as a record, a grading that raises or one the scoring axis cannot '
         "score). The fixed options are '--cut_ga', so each profile's own trained gathering threshold decides what "
         'is reported and no threshold is set for the scan, and one CPU, which does not change the result. Run '
         "check_profile_scan_request first; the Episode must declare the 'job_access' service.",
 'files': ('task.py',)}
