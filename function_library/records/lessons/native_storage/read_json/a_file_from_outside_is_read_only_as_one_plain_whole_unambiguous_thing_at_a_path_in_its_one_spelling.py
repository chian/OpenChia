LESSON = {'topic': 'A file that comes from outside is read only as one plain, whole, unchanged and unambiguous thing, '
          'at a path written in its one spelling with no link anywhere along it',
 'use_when': 'reading a request, a record or a file another process left, where the path itself arrived as '
             'data and the content decides what happens next: a link, a directory or a named pipe standing '
             'at the name, a file still being written, a path that can be spelled two ways, or JSON that can '
             'be read two ways must each be refused, not resolved into one reading',
 'files': ('task.py',),
 'with': ('path_value', 'directory', 'confined_file', 'regular', 'read_bytes', 'decode_json'),
 'says': 'The point. Each way a read could quietly give the wrong thing is closed by one refusal, in order: '
         "the path's text, every directory on the way, the thing at the name, the bytes while they are read, "
         "and the text's meaning. read_json(path) is all of them in a row and gives back a decoded value; "
         'anything else raises.\n'
         '\n'
         "1. The path's text (path_value). It touches no file. A path is accepted only as a non-empty string "
         'with no NUL, carriage return, line feed or backslash, written exactly as the normalised path '
         "prints (no doubled slash, no trailing slash, no '.' step), with no '..' part, not '.' or '/', not "
         'starting with two slashes, and absolute exactly when the caller says absolute: a root must be '
         'absolute and a name inside a root relative, and the wrong kind is refused, not corrected. Every '
         'function of the module that takes a path calls it first, so nothing below sees a path in a second '
         'spelling.\n'
         "2. The directories (the module's walk, and directory(path) which runs it and returns the path). It "
         "opens '/' and then each component in turn, each relative to the one before, with the flags that "
         'demand a directory and refuse a link (O_DIRECTORY, O_NOFOLLOW). A link at any component, a file '
         'where a directory should be, or a missing component raises OSError (FileNotFoundError for a '
         'missing one). Opening component by component instead of resolving the whole path at once is what '
         'lets every step refuse a link. So every path handed in must be written as its real path: a path '
         'that passes through a linked directory is refused even when it leads to the right file. With '
         'create=True each missing component is made with mode 0o700 and an existing one is accepted, which '
         'says the directory is there, not that it is new.\n'
         '3. The thing at the name. confined_file(root, relative) walks to the parent, looks at the name '
         'without following a link, and returns the path if nothing is there or a plain file is; a link, a '
         'directory or a pipe at the name raises ValueError. It returns a path, not an open file, and an '
         'absent name is not its error: the absence shows at the open. Naming first and opening second is '
         "what tells 'not there' (FileNotFoundError at the open) from 'something else is there' (ValueError "
         "at the naming). regular(path) is the open: under the parent's descriptor it opens the name with "
         'O_NOFOLLOW and O_NONBLOCK (so a named pipe does not hold the caller until someone writes to it), '
         'then asks the open descriptor, not the path, what it is, and raises ValueError unless it is a '
         'plain file. A link at the name raises OSError, and so does a directory, which cannot be made into '
         'a stream. Because the check is made on the descriptor that is then read, a name swapped between '
         'check and read cannot give other bytes than the ones checked; a caller can also act on that '
         'descriptor, as the programs that use this module do when they make each file they observe '
         'read-only before pinning it.\n'
         "4. The bytes while they are read (read_bytes). It notes the open file's record (device, inode, "
         'size, modification and change time), reads everything, and compares the record again; any '
         'difference raises ValueError, so bytes that may be half old and half new are never returned. '
         'file_pin and retain_input make the same comparison on files they read in blocks. read_bytes holds '
         'the whole file in memory and has no limit: it is for a small file whose content decides the next '
         'step. An input that is large and must be kept and bounded goes through retain_input, which copies '
         'and measures it.\n'
         '5. The meaning (decode_json). It is json.loads with two hooks: a key that repeats in one object '
         'raises ValueError, where the standard decoder would keep the last one without saying so; and the '
         'words NaN, Infinity and -Infinity, which are not JSON, raise ValueError. Malformed JSON raises the '
         "decoder's own error, a ValueError too. The hooks see those words only: a number too large for a "
         'float, such as 1e999, is still read as infinity. A designer who needs every value finite checks '
         'the decoded value as well.\n'
         '\n'
         "Reading and shape are two steps. read_json answers 'is this one clear, whole piece of data'; it "
         "checks nothing of the value's shape. The two programs that use it check the shape at once as a "
         'closed form: the envelope holds exactly its operation and its arguments, the operation is the one '
         'the program is for, and the request inside is validated in full before anything runs. Each refusal '
         'of this module carries one short code naming the check that failed, so the step above can name '
         'it.\n'
         '\n'
         'Where the guarded read is used and where it is not. The programs read with it the request another '
         'process handed them, and observe through confined_file and regular each file an outside program '
         'left. The code that reads back the handles, receipts and dispositions it published itself with '
         'atomic_json reads them with a plain read and json.loads.\n'
         '\n'
         'Fixed numbers: none. The refused characters and parts, the open flags, the five fields compared '
         'and the mode 0o700 are what make a path one text and a read one clear thing; none takes a decision '
         'from an Episode.',
 'shows': 'import os, tempfile\n'
          'from function_library.records.native_storage import confined_file, decode_json, immutable_json, '
          'path_value, read_json, regular\n'
          '\n'
          "for text, absolute in (('/a/../b', True), ('/a//b', True), ('a/b/', False), ('/a', False), ('b', "
          'True)):\n'
          '    try:\n'
          '        path_value(text, absolute=absolute)\n'
          '    except ValueError:\n'
          '        pass\n'
          '    else:\n'
          '        raise AssertionError(text)\n'
          'with tempfile.TemporaryDirectory() as root:\n'
          "    immutable_json(root + '/request.json', {'operation': 'run', 'arguments': {'threads': 2}})\n"
          "    assert read_json(root + '/request.json') == {'operation': 'run', 'arguments': {'threads': "
          '2}}\n'
          "    os.symlink(root, root + '/linked')\n"
          "    os.mkfifo(root + '/pipe')\n"
          "    with open(root + '/bad.json', 'w') as stream:\n"
          '        stream.write(\'{"a": 1, "a": 2}\')\n'
          "    for name, error in (('linked/request.json', OSError), ('pipe', ValueError), ('bad.json', "
          "ValueError), ('missing.json', FileNotFoundError)):\n"
          '        try:\n'
          "            read_json(root + '/' + name)\n"
          '        except error:\n'
          '            pass\n'
          '        else:\n'
          '            raise AssertionError(name)\n'
          "    assert confined_file(root, 'absent.json') == __import__('pathlib').Path(root + "
          "'/absent.json')\n"
          '    try:\n'
          "        confined_file(root, 'linked')\n"
          '    except ValueError:\n'
          '        pass\n'
          '    else:\n'
          "        raise AssertionError('a link at the name was accepted')\n"
          "    with regular(root + '/request.json') as stream:\n"
          "        assert stream.read().endswith(b'\\n')\n"
          'for raw in (\'{"a": NaN}\', \'[Infinity]\'):\n'
          '    try:\n'
          '        decode_json(raw)\n'
          '    except ValueError:\n'
          '        pass\n'
          '    else:\n'
          '        raise AssertionError(raw)\n'
          "assert decode_json('[1e999]') == [float('inf')]",
 'runs': 'python',
 'seen_in': (('records/native_storage.py',
              'path_value, _directory_fd and directory, confined_file, regular, _stable and read_bytes, '
              'decode_json and read_json: each refusal on its own, and read_json composing them'),
             ('tools/muscle_alignment_driver.py',
              'main reads the request envelope with read_json, then checks it as a closed form; '
              '_observed_files names each file left with confined_file and opens it with regular'),
             ('tools/iqtree_phylogeny_driver.py',
              'the same first read and the same observation of each file left'),
             ('records/native_receipt_file.py',
              'atomic_json publishes files the same code later reads back with a plain read')),
 'leads_to': (('records/lessons/native_storage/retain_input/an_outside_program_runs_once_in_its_own_directory_on_measured_input_and_leaves_one_record_published_once.py',
               'the attempt this read starts: the measured copy of the input, the program pinned before and '
               'after, and the record published once'),
              ('records/lessons/native_record_identity/native_record_digest/a_record_is_named_by_the_digest_of_one_fixed_json_text_so_the_same_content_is_the_same_name_and_keeping_it_again_changes_nothing.py',
               'the same strictness applied to a value before it is hashed, compared or stored, which also '
               'refuses an infinite number however it was written'))}
