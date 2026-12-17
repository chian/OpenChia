LESSON = {'topic': 'abi_of_the_machine_that_ran',
 'use_when': 'recording what machine layout produced a retained result, so that a binary file made elsewhere is not '
             'read as if it were made here',
 'files': ('task.py',),
 'says': 'native_abi() observes the byte order, the float format and the byte widths of the C integer and float '
         'types of the machine this process runs on, and returns them as a plain record. The float format is named '
         '"ieee754_binary64" only when the double is eight bytes, radix two, 53 mantissa digits, and its bytes in '
         'memory are those of 1.0 in the machine\'s own order; otherwise it is "unsupported". It observes only the '
         'producer: it never infers the layout of a database someone else made. Keep it in the record of a run that '
         'reads binary files, so a later reader can compare it with the layout a binary input says it came from; the '
         'driver does this before it lets an exact-match search read a database.',
 'shows': 'from function_library.tools.native_hmmer_preparation_driver import native_abi\n'
          'abi = native_abi()\n'
          "print(abi['byte_order'], abi['uint32_bytes'])",
 'runs': 'python'}
