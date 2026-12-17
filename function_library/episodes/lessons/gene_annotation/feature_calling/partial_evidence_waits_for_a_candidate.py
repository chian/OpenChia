LESSON = {'topic': 'Partial evidence kept as claims that wait for a candidate, and that add to one as soon as any '
          'tool calls it',
 'use_when': 'some tools state a whole candidate with its bounds and others only a part of one, and the '
             'partial evidence must stand and earn on its own before any whole candidate exists',
 'files': ('credit.py', 'task.py', 'messages/final_to_parent.py'),
 'says': 'A statement with both ends is a feature call; one with one end or none is a claim, which stands on '
         'its own and gathers support as calls emerge from other tools, so nothing depends on a full call '
         'coming first. Calls of one type that are the same form one slot (coding calls reading shared '
         'letters in one frame; other types sharing at least SAME_SHARE, 0.8, of the longer call). A claim '
         'sits in, and adds to, every slot of its type, strand and frame that wholly includes it with its '
         'claimed ends; a claim no slot includes waits, kept with its support and adding to no score. Claims '
         'are never joined and no positions are made up from them. A waiting claim earns when found, and '
         'that is taken off the entry of the slot that later counts it. The model sees waiting claims as '
         'real evidence, so it can choose a tool that could give them a call; the parent gets them beside '
         'the calls. SAME_SHARE is a cut inside scoring code and takes no decision from the Episode.',
 'leads_to': (('grading/lessons/taxon_candidates/target_table/nested_candidates_add_up_and_claims_wait.py',
               'The exact test of when a claim sits in a slot (every version of the slot tried, its claimed '
               "ends at the version's ends, the same frame) and how what a waiting claim earned is set "
               'against the entry of the slot that later counts it.'),
              ('grading/lessons/feature_candidates/same_slot/one_candidate_nested_or_rivals_from_located_statements.py',
               'How calls with both ends are gathered into one slot, and how a coding claim that stops short '
               "of the stop codon is moved over it so it can sit in a gene finder's call."),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/fetched_graded_and_turned_into_claims_in_one_go.py',
               "Where a search's claims come from: each place on the sequence where hits say the same, "
               'valued by the hit-list rule on the go that fetches the report.'))}
