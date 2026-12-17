LESSON = {'topic': 'Reading a file too long for one ask in windows: where a window ends, what it repeats, and how the '
          "windows' answers combine",
 'use_when': 'questions must be answered of the whole of a text that one model ask cannot take, without '
             'cutting it, so that what a seam splits is not lost, nothing is counted twice, and each '
             'question is combined across the parts as it should be',
 'files': ('task.py',),
 'says': 'answers_to never cuts the file or the questions; it divides them among asks. A text too long for '
         'one ask is read in windows, never cut, and reading in windows asks for care at three places: the '
         'seams, which can split what a question is about; the overlap, which could be counted twice; and '
         "the combining of each window's answers into the file's. Questions first: the first ask takes every "
         'question with the whole file; an ask the service refuses, or whose reply cannot be used, is made '
         'again over each half of its questions. Only when one question alone is refused is the file read in '
         'windows. Where a window ends: at a natural boundary, the coarsest kind found in the middle half of '
         'the text (a blank line, then a line end, ". ", "; ", ", ", a space), the one nearest the middle; a '
         'text with none is cut at its middle. What it repeats: the unit before the seam starts the next '
         'window again, so whatever the seam touches stands whole in one window, and the next ask is shown '
         'that part apart as read already, so it is not counted twice; the unit is repeated only when it is '
         'shorter than what is new in the next window, so splitting always shrinks a window. How answers '
         'combine: each window\'s ask answers every open question for the whole file as "settled yes", '
         '"settled no" (true or false whatever follows, as when a question about every item meets one that '
         'fails it), "so far yes" or "so far no", each with a note carried to the next window. A settled '
         'answer must quote words of its window, which code looks for there (case and runs of spaces aside); '
         'one whose words are not found is taken as so far, with quote_not_found. A settled question is '
         'final and not asked again; one answered only so far takes its last answer. reading["how"] says, '
         'for each question, the window that settled it and its words, or that it was answered so far to the '
         'last window. Its fixed numbers pass because no decision of an Episode turns on them: the halving '
         'of the questions, the middle and middle half of a text, and the order of the boundaries decide '
         'only how the work is divided among asks, and every question is still answered of the whole file. A '
         'window with fewer than two new characters that is still refused cannot be split further, and '
         'raises RequestRefused. Any RequestRefused an ask raises is read as too large an ask and sets off '
         'this splitting; a reply that cannot be used for one question alone raises its Rejection, and '
         'ModelUnavailable passes through. The number of asks grows with the splitting, and '
         'reading["answer_asks"] counts them.',
 'shows': 'import asyncio\n'
          'import re\n'
          '\n'
          'from function_library.judging.judging import SETTLED_YES, SO_FAR_NO, answers_to\n'
          'from function_library.model_asking.model_asking import RequestRefused\n'
          '\n'
          '\n'
          'async def ask(role, instructions, text, admit, form):\n'
          '    # A made-up ask that refuses anything longer than 300 characters, and finds the word Zeta in '
          'what it is shown.\n'
          '    if len(text) > 300:\n'
          '        raise RequestRefused("too long for one ask")\n'
          '    shown, questions = text.split("THE QUESTIONS", 1)\n'
          '    numbers = [int(n) for n in re.findall(r"(?m)^(\\d+)\\. ", questions)]\n'
          '    if "Zeta" in shown:\n'
          '        return admit({"answers": [{"question": n, "answer": SETTLED_YES, "note": "names Zeta", '
          '"quote": "Zeta"} for n in numbers]})\n'
          '    return admit({"answers": [{"question": n, "answer": SO_FAR_NO, "note": "no Zeta yet"} for n '
          'in numbers]})\n'
          '\n'
          '\n'
          'content = "\\n\\n".join(f"Paragraph {i}: nothing of note here, only words to fill the file." for '
          'i in range(8)) + "\\n\\nLast: Zeta is named."\n'
          'by_version, reading = asyncio.run(answers_to(content, [{"questions": ["Does the file name '
          'Zeta?"]}], ask))\n'
          'assert by_version == [[True]]\n'
          'assert reading["file_windows"] > 1\n'
          'assert reading["how"][0]["quote"] == "Zeta"',
 'runs': 'python',
 'leads_to': (('judging/lessons/judging/answers_to/answering_the_questions_of_the_whole_file.py',
               'what answers_to returns, the answers by version and the account of the reading, and which '
               'errors it raises that judge_file turns into a failure'),
              ('model_asking/lessons/windows/windows/read_in_windows_never_cut.py',
               "the plainer windows a go's own view is read in, halves at the line break nearest the middle "
               "with no overlap, beside which these windows' natural boundaries and repeated unit are the "
               'adjustment for answers that must be counted once'),
              ('model_asking/lessons/model_asking/RequestRefused/the_service_refuses_the_request.py',
               'what a refused request means and why the same ask is refused every time, which is why a '
               'refusal here sets off splitting rather than asking again'),
              ('model_asking/lessons/windows/window_at/read_on_and_notes.py',
               'how notes are carried from part to part when a model reads on through its own long view, the '
               "same device as the note each window's answer carries here"))}
