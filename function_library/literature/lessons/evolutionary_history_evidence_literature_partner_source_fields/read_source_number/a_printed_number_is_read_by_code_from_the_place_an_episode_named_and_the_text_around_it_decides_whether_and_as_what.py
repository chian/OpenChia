LESSON = {'topic': 'A printed number is read by code from the place an Episode named, in a closed grammar, and the '
          'text printed around it decides whether it may be read and as what; the readers differ in how the '
          'place is named, what markup they accept and whether a limit or an approximation is kept or '
          'refused',
 'use_when': 'taking a number a source prints in marked-up text (a sentence of article XML or of a web page, '
             'a table cell) into controlled data for arithmetic or grading, where the Episode chooses the '
             'place and code must read exactly what is printed there, and a clipped digit, a limit sign, an '
             'approximation word, a range, a plus-or-minus, hidden text or a caption must not turn the '
             'number into something it is not',
 'files': ('task.py',),
 'with': ('number_selector_schema',),
 'says': 'Point. A number taken from marked-up text is read by code from the place an Episode named, and the '
         'Episode never types the number: the request holds places and names only, so every number returned '
         'was found in the printed bytes. Whether the number may be read at all, and as what, is decided by '
         'the text printed around it, through a closed grammar: what the grammar does not recognise is '
         'refused with a code that names it, and nothing is repaired or guessed. The modules say what this '
         'establishes: bytes, lexical boundaries and unit arithmetic, never which experiment or subject the '
         "number belongs to, which stays the Episode's selection (a paragraph reader's subject word is "
         'checked only for being present as a whole word, and the store of its reading records that presence '
         'is not attribution).\n'
         'What the two readers of a selected numeral (read_source_number and read_ion_number) do the same. '
         'The token must be one plain decimal (sign, digits, decimal part, exponent; the Unicode minus '
         'allowed; read_ion_number also reads two more forms, below). A token cut out of a longer one is '
         'refused (partial_source_numeric_token): a digit, letter, underscore, sign, point or exponent mark '
         'just before it, or a digit, sign, point or exponent just after it; a full stop after it is allowed '
         "only where a sentence ends (a blank, a closing bracket, ';', ':' or nothing follows). A value that "
         'is not finite, or whose nonzero digits become 0.0 as a float, is refused (numerical_model_range). '
         "The text beside the number is taken from the source's own bytes, not from the quote: inline tags "
         '(italics, superscripts) have no width, and escaped characters are decoded after the tags are gone, '
         "so an escaped '<' is a sign and never a tag. One end of an interval (after between, from, range, "
         "interval, CI, confidence interval, or a dash or 'to' between digits) is refused, and so are a "
         'number after a plus-or-minus, SD or SEM where a value and not a spread is read (read_source_number '
         'refuses it only in the role rate; read_ion_number whenever it is not reading a spread), and a '
         "detection or quantification limit printed with no comparison sign. 'between' has one exception, "
         'tried only after the interval guard has fired, so the guard itself is not loosened: a sentence '
         "recognised whole as an allocation ('cells were divided between 2 flasks, and 5 uM ATP was added to "
         "each respective flask', with the selected number one of the listed amounts) gives a point; a "
         'wording only nearly that stays an interval. Recognised whole means: was, were, is or are '
         '(optionally equally or evenly) and divided, distributed, split, allocated or dispensed before '
         "'between'; a count (digits or a number word up to ninety-nine) of flasks, wells, vessels, tubes, "
         "cuvettes or containers, optionally of a volume each; 'and'; a list of amounts, each a number, a "
         "unit of concentration and a label; 'was' or 'were added to each, the or their respective' and the "
         'same vessel word, ending the clause. Only bare formatting tags are set aside for this test; a tag '
         "with attributes cannot make a match. The code's rule for it: it classifies the syntax of one "
         'candidate and never its operands, unknown syntax stays unknown, and the caller finds candidates '
         'separately, since the absence of a candidate is no evidence of coordination.\n'
         'Variation one: how the place is named. (a) A paragraph named by identifiers, the number found by a '
         'fixed sentence grammar: read_jats_quantity (article XML) and read_html_quantity (a web page). The '
         'Episode names the section, the paragraph, a subject word, the quantity and, for a Km, the analyte. '
         'The reader refuses a paragraph with no matching expression (quantity_expression_unavailable) or '
         "with two or more (ambiguous_quantity_expression), so it never picks one. It reads 'specific "
         "activity of N [± N] UNIT' and '[apparent] Km = N [± N] UNIT for ANALYTE'; the HTML reader reads "
         "the Km only, and also 'The Km of the transporter NAME for ANALYTE measured in intact cells was N "
         "UNIT'. A censored value, a range or a missing unit finds no expression. A printed spread comes "
         "back as kind 'unspecified', because prose does not say whether it is an SD or an SEM, with no "
         "count; with no spread the kind is 'unreported'. The reading returns the paragraph's text and the "
         'expression with its offsets in that text (characters, not bytes), the article and the identifiers '
         'staying the locators of the original. Use it where the number sits in a sentence of one of these '
         'shapes and the Episode can name the paragraph; any other wording is out of its reach, and a number '
         'in an already acquired delimited or JSON table has readers of its own (rate_reader, '
         "binding_reader). (b) A passage and the numeral's positions inside it, filled through "
         'number_selector_schema (a witness and two offsets, no field for a value): read_source_number and '
         'read_ion_number. Use it where printed forms vary (table cells, free sentences): the Episode points '
         'at the numeral and the guards decide what it may be.\n'
         'Variation two: what markup a paragraph may be. read_jats_quantity takes an article that parses as '
         'XML, with at most one external document type declaration, left untouched and never fetched (the '
         'parser does not load it); an internal subset, an entity declaration and any entity reference '
         'beyond the five of XML are refused, so a document cannot define a name that expands into other '
         "text. The paragraph's own words count, inline markup flattened (a Km written with a subscript m "
         'reads as Km); embedded figures, tables and captions do not, so that a caption cannot supply an '
         'uncertainty for the prose. A paragraph inside one of them, or inside a child section between it '
         'and the named section, is refused (paragraph_not_direct_prose): a caption paragraph is not direct '
         'prose even under the named section. Identifiers are looked up across the whole article first and '
         'must occur once, so a duplicate elsewhere cannot redirect the request. read_html_quantity is the '
         'same reading adjusted for a page that is not XML. The page is taken only as written: each tag is '
         "checked against the original characters, because a lenient parser's implied closure would turn "
         'invalid prose into a convenient paragraph (a paragraph still open when another paragraph, section, '
         'division, figure or table starts is malformed_html; repeated attributes, an unclosed comment, a '
         'processing instruction and any declaration but one HTML doctype are refused; an identifier used '
         'twice anywhere is refused). Text a reader of the page does not see does not count: figures, '
         'captions, tables, scripts, styles, templates, iframes, objects, svg and math, and elements with '
         'the hidden or inert attribute, aria-hidden true, the classes hidden, d-none, sr-only or '
         'visually-hidden, or an inline style setting display none, visibility hidden or collapse, or '
         'content-visibility hidden. An inline style with a comment or an escape is refused '
         '(unsupported_inline_style) rather than evaluated, so visibility set only by an external style '
         'sheet is outside the reader. A paragraph inside left-out or hidden material is refused as not '
         'direct prose, as in the XML reader. Where two elements meet at digits a space is put between them, '
         'so markup never joins two numbers. A paragraph may also be named direct_paragraph:N, the '
         "zero-based position among the section's visible direct paragraphs. The subject and the analyte "
         'must both stand in the paragraph as whole words, and an expression must end the paragraph or be '
         'followed by a point, comma, colon, semicolon, question or exclamation mark or a bracket. One '
         'adjustment only the HTML reader has: before matching it counts every place where a Km is stated as '
         'a measurement (a comparison sign after Km, or the wording of the second sentence, a limit or '
         'another analyte included) and refuses more than one as ambiguous even when only one can be parsed, '
         "so the one that parses never stands for a paragraph that states two; a Km only mentioned ('to "
         "determine the Km for uptake') is not counted. The XML reader counts only what its grammar matches, "
         "so in 'Km = 3 mM for glucose. Km < 9 mM for glucose.' it reads the 3 where the HTML reader "
         'refuses. A designer wants that count where a paragraph may state a second value in a form the '
         'grammar cannot read. Both readers return the same fields, and the store of one reported number '
         '(populate) calls the HTML reader when the source kind is primary_html and the XML reader '
         'otherwise, so it builds the same sheet from either.\n'
         'Variation three: what the text around a selected numeral may make it. read_source_number is '
         "strict: it gives a point or, for the role rate only, an upper limit, lt for '<', 'less than' or "
         "'below' and le for '<=', 'at most', 'no more than' or any wording with 'equal'; for the roles "
         'spread and condition the same limit is refused (plain_source_point_required). An approximation, a '
         "lower bound ('>', 'at least', 'or more', 'and above'), a negated comparator, 'or less' or 'and "
         "below' after it, a percentage or relative error for a spread, a mantissa followed by '× 10' and a "
         'comma-grouped number are refused, and a spread must not be negative '
         '(nonnegative_source_number_required); the minus of a plus-or-minus before a spread is not taken '
         'for a clipped sign. raw_number keeps the exact token so that a later conversion is exact on the '
         'decimal. For a qualifier before the number it lets a structural tag (cell, row, paragraph, line '
         "break) stand as a space, so a '<' in the cell before is still seen; only the dash or 'to' of an "
         "interval is looked for inside the number's own table field, so a signed value in the next cell is "
         'not the other end of its range; a soft line break cannot hide a sign, a decimal point or an '
         'exponent. read_ion_number keeps what the strict reader refuses: ge, le, gt, lt, lower_limit and '
         'upper_limit from the words before it, an approximation flagged (adjacent_approximate) with the '
         'relation left as it is, and a plus-or-minus after it noted and not interpreted '
         '(adjacent_uncertainty_uninterpreted). It also reads a comma-grouped number and a bare printed '
         'power of ten (10<sup>3</sup>), holds the value as an exact fraction (rational and fraction turn it '
         'into a pair of integer texts and back, so a saved sheet keeps exact bounds), and gives a '
         'measurement key made from the artifact and the byte span, so the same numeral reached twice is one '
         'measurement. It refuses a numeral joined to another by an operator (/, ×, *, +, ^, times, x) and '
         "two different relations or a 'not' before it (source_qualification_conflicting). Its look on both "
         "sides stops at the number's own field (a cell, a paragraph, a list item; a line break is not a "
         "wall), so a '<' in the cell before is not seen. Its caller, the reader of ion discrimination, "
         'turns an interval, an untyped limit, a form it does not read and a number out of range into a '
         'named reason in an unavailable cell, so the sheet keeps its other cells, and lets every other '
         'refusal stop the call. A designer takes the strict reader where the number goes on as an exact '
         "operand (a grader's literal number, a spread, a condition, the amount in a unit's definition), and "
         'the keeping reader where the calculation after it carries a limit through exact interval '
         'arithmetic, as the ion calculations do with the fractions it saves.\n'
         'The two kinds of evidence. Each of these files has a copy for the other kind; the readers are the '
         'same code in both, read_source_number included. The copies of partner_source_fields differ only in '
         'that this one also has convert_source_number and validate_source_spread_unit, which belong to the '
         'reading of units.\n'
         'Fixed numbers: none takes a decision of an Episode. The lists of qualifier words, signs, tags, '
         'hidden classes and sentence shapes are the closed vocabulary of what the guards can see; a '
         'qualifier not on them (up to, over, nearly) is not seen, and the number reads as a point. The '
         'exponent range -323 to 308 of a printed power of ten is the range of a double. The unit factors of '
         'the paragraph readers are equivalences of one unit.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_assay_inputs import '
          '_Sources\n'
          'from function_library.literature.evolutionary_history_evidence_literature_experimental_contracts '
          'import ExperimentalContractError\n'
          'from function_library.literature.evolutionary_history_evidence_literature_partner_source_fields '
          'import read_source_number\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_ion_discrimination_numbers '
          'import read_ion_number\n'
          'from function_library.literature.evolutionary_history_evidence_literature_prose_reader import '
          'read_jats_quantity\n'
          'from function_library.literature.evolutionary_history_evidence_literature_html_quantity_reader '
          'import read_html_quantity\n'
          '\n'
          'def selector(text, numeral):\n'
          '    start = len(text[:text.index(numeral)].encode())\n'
          "    witness = {'source_ref': 's1', 'representation': 'original', 'start': start, 'end': start + "
          'len(numeral.encode())}\n'
          "    sources = _Sources(lambda ref, representation: {'artifact_ref': 'a1', 'content': "
          'text.encode()})\n'
          "    return {'witness': witness, 'number_start': 0, 'number_end': len(numeral)}, sources\n"
          '\n'
          "def strict(text, numeral, role='rate'):\n"
          '    chosen, sources = selector(text, numeral)\n'
          '    try:\n'
          "        return read_source_number(chosen, sources=sources, role=role)['relation']\n"
          '    except ExperimentalContractError as error:\n'
          '        return error.code\n'
          '\n'
          'def keeping(text, numeral):\n'
          '    chosen, sources = selector(text, numeral)\n'
          '    try:\n'
          '        number = read_ion_number(chosen, sources=sources)\n'
          "        return number['relation'], number['adjacent_approximate']\n"
          '    except ExperimentalContractError as error:\n'
          '        return error.code\n'
          '\n'
          "assert strict('<td>&lt; 0.5</td>', '0.5') == 'lt'\n"
          "assert strict('<td>&lt; 0.5</td>', '0.5', 'spread') == 'plain_source_point_required'\n"
          "assert strict('<td>&lt;</td><td>0.5</td>', '0.5') == 'lt'\n"
          "assert keeping('<td>&lt;</td><td>0.5</td>', '0.5') == ('point', False)\n"
          "assert strict('<td>&gt; 0.5</td>', '0.5') == 'lower_bound_source_number_unsupported'\n"
          "assert keeping('<td>&gt; 0.5</td>', '0.5') == ('gt', False)\n"
          "assert strict('<td>about 3</td>', '3') == 'approximate_source_number_unsupported'\n"
          "assert keeping('<td>about 3</td>', '3') == ('point', True)\n"
          "assert strict('<td>0.5–0.9</td>', '0.5') == keeping('<td>0.5–0.9</td>', '0.5') == "
          "'interval_source_number_unsupported'\n"
          "assert strict('<td>3.2</td>', '3') == keeping('<td>3.2</td>', '3') == "
          "'partial_source_numeric_token'\n"
          "assert strict('<td>5 ± 0.2</td>', '0.2') == 'uncertainty_is_not_rate_point'\n"
          "assert strict('<td>5 ± 0.2</td>', '0.2', 'spread') == 'point'\n"
          "allocation = '<p>Cells were divided between 2 flasks, and 5 uM ATP was added to each respective "
          "flask.</p>'\n"
          "assert strict(allocation, '5') == 'point'\n"
          "assert strict(allocation.replace('flask.', 'flask and held.'), '5') == "
          "'interval_source_number_unsupported'\n"
          '\n'
          'xml = (\'<article><body><sec id="s1"><p id="p1">Enzyme E1 showed apparent Km = 12 ± 2 mM for '
          "glucose.'\n"
          '       \'<fig id="f1"><caption><p id="p2">Km = 9 mM for '
          "glucose</p></caption></fig></p></sec></body></article>')\n"
          "reading = read_jats_quantity({'source_ref': 's', 'artifact_ref': 'a', 'xml': xml, "
          "'representation': 'primary_jats'},\n"
          "                             section_id='s1', paragraph_id='p1', expected_subject='E1',\n"
          "                             quantity='apparent_km', analyte='glucose')\n"
          "assert (reading['value'], reading['unit'], reading['uncertainty']['kind']) == (12000.0, 'uM', "
          "'unspecified')\n"
          "source = reading['source']\n"
          "assert source['paragraph_text'][source['expression_start']:source['expression_end']] == "
          "source['expression']\n"
          '\n'
          "def page(html, paragraph='p1'):\n"
          '    try:\n'
          "        return read_html_quantity({'source_ref': 's', 'artifact_ref': 'a', 'html': html, "
          "'representation': 'primary_html'},\n"
          "                                  section_id='s1', paragraph_id=paragraph, "
          "expected_subject='E1',\n"
          "                                  quantity='apparent_km', analyte='glucose')['value']\n"
          '    except ExperimentalContractError as error:\n'
          '        return error.code\n'
          '\n'
          'shown = \'<section id="s1"><p id="p1">In E1, Km = 3.0 mM for glucose.<span class="hidden"> Km = 9 '
          "mM for glucose.</span></p></section>'\n"
          'assert page(shown) == 3000.0\n'
          'assert page(\'<section id="s1"><p id="p1">In E1, Km = 3.0 mM for glucose.<p>x</p></section>\') == '
          "'malformed_html'\n"
          'assert page(\'<section id="s1"><p id="p1">In E1, Km = 3.0 mM for glucose. Km &lt; 9 mM for '
          "glucose.</p></section>') == 'ambiguous_quantity_expression'\n",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_partner_source_fields.py',
              'read_source_number and number_selector_schema: the strict reader of a selected numeral; '
              '_relation holds the guards, _between_numeric_scope the one exception, _contexts and '
              '_interval_contexts the two scopes of the look'),
             ('literature/experimental_activity_evidence_literature_partner_source_fields.py',
              'the same number reader for the other kind of evidence, the same code'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_numbers.py',
              'read_ion_number: the reader that keeps every relation and flags an approximation, reads '
              'grouped numbers and a printed power of ten, holds an exact fraction (rational, fraction) and '
              "looks only inside the number's field; it takes the interval guard and the 'between' exception "
              'from partner_source_fields'),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_numbers.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_prose_reader.py',
              'read_jats_quantity: a paragraph of article XML named by identifiers, the declarations it '
              'accepts, the direct prose it reads and its two sentence shapes; its intake '
              '(_check_declarations, _direct_paragraph_text, _tag) is taken over by the reader of a relative '
              'percentage (ratio_reader) and the reader of printed relative-signal sources '
              '(ratio_source_inputs), so they read the same text'),
             ('literature/experimental_activity_evidence_literature_prose_reader.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_html_quantity_reader.py',
              'read_html_quantity: the paragraph reader adjusted for HTML: nothing repaired, hidden text '
              'left out, a paragraph named by position too, and every stated Km counted before matching'),
             ('literature/experimental_activity_evidence_literature_html_quantity_reader.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_partner_defined_units.py',
              "read_defined_rate_unit reads the amount of a unit's definition with read_source_number in the "
              'role condition, so it must be a plain point'),
             ('literature/experimental_activity_evidence_literature_partner_defined_units.py',
              'the same use of the strict reader in the copy for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_quantity_storage.py',
              'populate: calls the HTML or the XML paragraph reader by the source kind and builds the saved '
              'sheet from the reading, with the limits of what the reading establishes'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_inputs.py',
              '_read_quantity: which refusals of read_ion_number become a named reason in an unavailable '
              'cell and which stop the call'),
             ('literature/evolutionary_history_evidence_literature_rate_native_inputs.py',
              "_field_contexts, the look bounded by the number's field that read_ion_number uses"),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              "_read_number: a grader's literal number read with the strict reader in the role rate; on "
              'lower_bound_source_number_unsupported only, it reads an explicit lower limit itself and runs '
              'the other guards on what is left'),
             ('literature/evolutionary_history_evidence_literature_channel_inputs.py',
              'a measurement read in the role rate and its spread in the role spread, each then required to '
              'be a point')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_partner_source_fields/read_source_rate_unit/a_printed_unit_is_one_whole_token_from_a_closed_table_converted_by_an_exact_scale_and_a_unit_with_no_fixed_size_only_through_its_printed_definition.py',
               'the unit read beside the number: the closed tables, the unit printed beside a number and the '
               'unit a source defines for itself'),
              ('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the pattern these readers are the number-reading step of: the model says where, code reads'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/the_text_beside_a_number_is_read_inside_the_number_s_own_field.py',
               "the two scopes of the look beside a number, and why a structural tag ends the number's "
               'field'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/only_a_rate_may_be_a_limit_or_approximate_its_spread_and_count_must_be_plain_points.py',
               "the rate family's own reader over these guards, which keeps a lower limit or an "
               'approximation of a rate and requires a spread and a count to be plain points'),
              ('literature/lessons/evolutionary_history_evidence_literature_quantity_storage/LiteratureQuantityRepository/the_store_of_one_reported_number_keeps_the_literal_and_leaves_every_modelled_cell_empty.py',
               'what the store of one reported number keeps of a paragraph reading, and what it says the '
               'reading does not establish'))}
