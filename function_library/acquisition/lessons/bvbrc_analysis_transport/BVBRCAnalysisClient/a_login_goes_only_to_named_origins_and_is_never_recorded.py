LESSON = {'topic': 'A login read from the environment at send time, sent only to origins that were named, and shown '
          'as redacted in everything the call records',
 'use_when': 'a transport must authenticate to an outside service with a token that must not be stored, '
             'printed or returned; deciding where a credential is read from, which addresses may receive it, '
             'and what the kept record of the request shows',
 'files': ('task.py',),
 'says': 'BVBRCAnalysisClient is given the name of an environment variable (authorization_env, a plain '
         'identifier or ValueError), never the token. The token is read at the moment a request is sent, and '
         'is put on the request as its Authorization header. Before it is read, the address is checked '
         'against the origins allowed to receive it: scheme, host and port of every configured endpoint, '
         'plus any extra origins the caller lists (each without a path). An address outside them raises '
         'bvbrc_authorization_origin_unconfigured and a token that is missing or holds a line break or NUL '
         'character raises bvbrc_authorization_unavailable, both with outcome not_sent, so the token never '
         'goes to a place nobody named and an unusable one is a configuration fault and not a failed '
         'request. A download is sent without the credential at all (authorize is false for it), whatever '
         'address the caller passes. What is recorded never holds the token: the request record and the '
         'response headers of the snapshot show the values of authorization, proxy-authorization, cookie and '
         "set-cookie as '<redacted>', and the operands name the task or file, not the credential. Redirects "
         'are not followed, so a reply cannot move the token to another host. Use this where a service runs '
         "work on the caller's own account. A service that answers anyone needs no such client and sends "
         "nothing (the sibling route lesson). The origin sets and the variable's name are the caller's "
         'configuration; the only fixed thing is the list of four redacted header names, which names what a '
         'header is and no Episode decision turns on it.',
 'shows': 'from function_library.acquisition.bvbrc_analysis_transport import BVBRCAnalysisClient\n'
          '\n'
          "client = BVBRCAnalysisClient({'AppService': 'https://example.org/app'}, "
          "authorization_env='SOME_TOKEN_NAME')\n"
          "assert client.authorization_env == 'SOME_TOKEN_NAME'\n"
          'try:\n'
          "    BVBRCAnalysisClient({'AppService': 'https://example.org/app'}, authorization_env='not a "
          "name')\n"
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          "    raise AssertionError('the variable name is checked')",
 'runs': 'python',
 'seen_in': (('jobs/bvbrc_job_route.py',
              'BvbrcJobRoute.__init__ builds the client from the configured variable name; the route never '
              'holds, prints or returns the token'),),
 'leads_to': (('jobs/lessons/api_job_route/ApiJobRoute/a_job_at_an_outside_service_is_sent_once_asked_at_its_pace_and_fetched_once.py',
               'the route that uses this client, beside the public route that sends no credential at all'),
              ('acquisition/lessons/api_error_feedback/api_error_feedback/a_failed_call_hands_back_the_failure_itself_whole_and_the_tool_adds_what_it_made_of_it_beside.py',
               'the stronger cut the public clients make when a request carries a token: no header, no '
               'message, no cause, only counts and a digest'))}
