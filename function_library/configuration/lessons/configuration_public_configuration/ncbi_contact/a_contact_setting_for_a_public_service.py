LESSON = {'topic': 'A contact address a public service asks for: taken from the caller, the environment, then a saved '
          'user default, never guessed; kept with the run so reopening it gives the same value; and refused '
          'only at the one call that sends it, before anything is sent',
 'use_when': 'an outside service asks scripted callers for a contact address (or another small per-user '
             'setting), the value must come from the caller, the environment or a saved user default and '
             'never be guessed, a saved run must reopen with the value it started with, and a missing value '
             'must stop only the one call that needs it while every other source goes on',
 'files': ('task.py',),
 'with': ('public_config_path',),
 'says': 'The point: one lookup, ncbi_contact, answers what contact address a call to a public service '
         'carries, from three places in a fixed order: the value the caller passes, then the NCBI_EMAIL '
         'environment variable, then the user default saved in a small file. Nothing else is a source: no '
         'address is inferred from who is running, and the contact is a way for the service to reach the '
         'caller, not a login. The answer is a value, None when nothing is configured. The run keeps the '
         'value it was given; a missing one refuses only the call that would send it, before anything is '
         'sent.\n'
         '\n'
         'Not given and given as nothing are two different answers. The caller passes UNSET, a marker '
         'object, to mean it said nothing, and only then are the environment and the file read. An explicit '
         'value, None included, is authoritative: None comes back as None. The module says why: an explicit '
         'value, null included, is what holds when a saved run is reopened, and a saved null means '
         'unconfigured, not permission to take up a default the user saved later. Use a marker like UNSET '
         'wherever "not given" and "given as nothing" must lead to different things.\n'
         '\n'
         'Every value, from whichever place, goes through one shape test and is stripped: a string with '
         'exactly one "@", something on both sides of it and no whitespace. Anything else raises ValueError '
         '("invalid_ncbi_contact_email"): a bad caller, environment or stored value is refused loudly, never '
         'passed on to the service and never replaced by the next source. An empty NCBI_EMAIL counts as not '
         'set and falls through to the file. A missing file gives None; a file that cannot be parsed raises '
         "the parser's error. The test is the shape of an address only; whether it is deliverable is not "
         'checked. The file is public_config_path(): public.toml in a folder named for the program under '
         'XDG_CONFIG_HOME, or under ~/.config when that is unset or empty.\n'
         '\n'
         'Kept with the run. configured_tools(configuration) takes the settings a run rebuilds its tools '
         'from and returns a deep copy in which public["ncbi_email"] is the contact actually resolved: a key '
         'that is present (None included) is an explicit value and is checked and kept; a key that is absent '
         'is resolved now and written down. Store that copy with the run: given to configured_tools again, '
         'it keeps its value whatever the environment or the file say later. The dict passed in is left as '
         'it was, other keys pass through, and a missing dict or "public" part is made.\n'
         '\n'
         'Saving the default. save_ncbi_contact(email) writes the user default that ncbi_contact reads, and '
         'returns its path. It applies the same shape test first, and refuses None (ValueError '
         '"ncbi_contact_email_required"): saving is for a value the user supplied. The file is a closed '
         'form, a [public] table with the one key ncbi_email; if the file already holds any other table or '
         'key the save raises ValueError ("unexpected_persistent_public_configuration_fields") and writes '
         'nothing, so replacing the file never drops something else it held. The value is replaced, not '
         "merged, and the package's own defaults are not touched. The file is written whole or not at all: a "
         'temporary file in the same folder, flushed and fsynced, moved over the old one with os.replace, '
         'the folder fsynced, the temporary file removed if anything fails. The general way of writing a '
         'thing so that it is whole or absent is taught with the frozen library (see leads_to).\n'
         '\n'
         'Where the contact is needed. The acquisition clients of each kind of evidence resolve it once, '
         'when they are made: PublicClients.__init__ calls ncbi_contact(ncbi_email) with UNSET as the '
         'default, so a value passed in, None included, wins over the environment and the saved default, and '
         'the answer is kept. It is used in one place: blast puts it in the request of a sequence search for '
         'every action (submit, status, fetch). When the action is "submit" and no contact is kept, blast '
         'raises AcquisitionError("ncbi_contact_not_configured") with phase "local_preflight" and '
         'submission_outcome "not_sent" before anything is sent, so the record says that nothing reached the '
         'service. Status checks and fetches of a search already submitted, and every other source the '
         "clients read, are not held up: the clients' docstring says a missing contact affects the search "
         'submission only. The Episode is told before it chooses: the sequence-homology tool catalog puts '
         'ncbi_contact_configured into the configuration of its search tool, and its comment says this '
         'informs the Episode and neither selects another tool nor grants a permission. Build it this way '
         'when one call of a service needs a setting that the rest do not: resolve it once, hold the answer '
         'as a value (None meaning none), show the Episode whether it is there, and refuse at the one call '
         'that needs it with a failure that says it was not sent.\n'
         '\n'
         'The variation. The module is copied for each kind of evidence, and the copies differ only by what '
         'they leave out; ncbi_contact, public_config_path and the shape test are the same line for line in '
         'all four. This module is the whole thing: the reader, the saver and configured_tools; the '
         'sequence-homology and structural-homology clients take the contact from it. The '
         'evolutionary-history and gene-context copies are identical to each other and keep the reader and '
         'the saver but not configured_tools; their clients submit sequence searches. The '
         'experimental-activity copy keeps the reader alone, with no saver and no configured_tools: its '
         'clients resolve the contact and send it nowhere: they read UniProt, NCBI Entrez and other public '
         'sources without it and submit no sequence search. configured_tools and save_ncbi_contact are the '
         'halves a designer takes where a run is saved and reopened with its tools rebuilt from stored '
         'settings (configured_tools), or where a contact the user supplies is to be saved as the default '
         '(save_ncbi_contact). Where no call of a kind of evidence sends the contact, a designer keeps the '
         'reader alone, as the experimental-activity copy does: the copy then holds only what its '
         "acquisition calls, and nothing in it can write the user's file.\n"
         '\n'
         'No number in it is fixed for a decision of an Episode; the fixed things are names, the order of '
         'the three places and the shape test.',
 'shows': 'import os, tempfile\n'
          'from function_library.configuration.configuration_public_configuration import configured_tools, '
          'ncbi_contact, save_ncbi_contact\n'
          'from function_library.acquisition.evolutionary_history_evidence_acquisition import '
          'AcquisitionError, PublicClients\n'
          '\n'
          'os.environ["XDG_CONFIG_HOME"] = tempfile.mkdtemp()\n'
          'os.environ.pop("NCBI_EMAIL", None)\n'
          'assert ncbi_contact() is None\n'
          'save_ncbi_contact(" saved@example.org ")\n'
          'assert ncbi_contact() == "saved@example.org"\n'
          'os.environ["NCBI_EMAIL"] = "env@example.org"\n'
          'assert ncbi_contact() == "env@example.org"\n'
          'assert ncbi_contact("caller@example.org") == "caller@example.org"\n'
          'assert ncbi_contact(None) is None\n'
          'frozen = configured_tools({"other": 1})\n'
          'assert frozen == {"other": 1, "public": {"ncbi_email": "env@example.org"}}\n'
          'os.environ["NCBI_EMAIL"] = "later@example.org"\n'
          'assert configured_tools(frozen)["public"]["ncbi_email"] == "env@example.org"\n'
          'assert configured_tools({"public": {"ncbi_email": None}})["public"]["ncbi_email"] is None\n'
          'try:\n'
          '    ncbi_contact("not an address")\n'
          '    raise SystemExit("expected ValueError")\n'
          'except ValueError:\n'
          '    pass\n'
          'try:\n'
          '    PublicClients(ncbi_email=None).blast("submit", query_fasta=">q\\nMKV")\n'
          '    raise SystemExit("expected AcquisitionError")\n'
          'except AcquisitionError as error:\n'
          '    assert error.code == "ncbi_contact_not_configured" and error.submission_outcome == "not_sent"',
 'runs': 'python',
 'seen_in': (('configuration/configuration_public_configuration.py',
              'the whole module: ncbi_contact and public_config_path read, configured_tools keeps the '
              'resolved value with the run, save_ncbi_contact writes the default through the same shape test '
              'to the same path; the module holds configuration only and makes no request'),
             ('configuration/evolutionary_history_evidence_public_configuration.py',
              'the same reader and saver, without configured_tools'),
             ('configuration/gene_context_evidence_public_configuration.py',
              'identical to the evolutionary-history copy'),
             ('configuration/experimental_activity_evidence_public_configuration.py',
              'the reader alone: no saver and no configured_tools, for evidence whose acquisition sends no '
              'contact'),
             ('acquisition/evolutionary_history_evidence_acquisition.py',
              'PublicClients.__init__ resolves the contact once; blast refuses a submit with none, before '
              'sending, and carries the contact on every action'),
             ('acquisition/gene_context_evidence_acquisition.py',
              'the same resolution and the same refusal at submit'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              'the same, taking the contact from the whole module'),
             ('acquisition/structural_homology_evidence_acquisition.py',
              'the same, taking the contact from the whole module'),
             ('acquisition/experimental_activity_evidence_acquisition.py',
              'the contact is resolved and kept, and no call sends it'),
             ('tools/sequence_homology_evidence_tools.py',
              "the search tool's configuration in the catalog says ncbi_contact_configured, so the Episode "
              'sees whether a submission would be refused before it chooses')),
 'leads_to': (('configuration/lessons/sequence_homology_evidence_process_options/SequenceHomologyEvidenceLibrary/what_a_run_reads_is_frozen_whole_or_absent_and_proved_again_on_every_read.py',
               'the general way of writing a file so that it is whole or absent, and when a setting is '
               "replaced by each save rather than frozen as one run's own copy"),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/PublicClients/each_method_is_one_lookup_that_decides_nothing_and_a_request_too_early_is_refused_with_how_long_to_wait.py',
               'the client that carries the contact on every request of a sequence search, and the other '
               "refusals it makes before anything is sent, such as a request that comes before the service's "
               'spacing allows'),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/AcquisitionError/a_failed_lookup_is_a_code_that_carries_what_came_back_and_whether_anything_was_sent.py',
               'what such a refusal raises: its code, its phase, and why "not_sent" differs from a failure '
               'whose outcome the client does not know'))}
