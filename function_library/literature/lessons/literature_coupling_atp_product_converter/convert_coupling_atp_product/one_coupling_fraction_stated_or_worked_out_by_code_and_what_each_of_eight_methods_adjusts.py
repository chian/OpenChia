LESSON = {'topic': 'A coupling of two measured sides of one reaction is carried as ONE fraction where larger is '
          'stronger, taken as the paper states it or worked out by code by exact arithmetic on stated '
          'numbers and marked derived; eight methods share that pattern and adjust where and from what the '
          'link is worked out, whether a worked-out link keeps a spread, which side of the stoichiometric '
          'bound is judged, and which unstated control weighs most',
 'use_when': 'turning a measured relation between two quantities of one process (something consumed and '
             'something made, delivered and recovered, put in and accounted for, a labelled source and the '
             'label found in the output, a side product and the wanted product) into evidence that can be '
             'ranked; when a paper may print the relation itself, write it another way round, or give only '
             'the two sides it can be worked out from; when deciding whether a number worked out from stated '
             'numbers keeps a spread; when a value above what is physically possible must be told from a '
             'strong result and a low value from a failed experiment; and when choosing which missing '
             'control should count most against such a result',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_coupling_atp_product_converter.py',
              'the plainest variant of the converter: _links works the link out here, not in the grader, and '
              'only from per-product numbers (coefficient over cost, coefficient times ratio, one over '
              'cost), because the form gathers no amount or rate of the product side; a derived link carries '
              "the cost's spread through the derivative (coefficient times spread over cost squared); judges "
              'the basal share (linear in the net share, 0.10 to 1.0), the share of nucleotide consumed (log '
              'of the ADP to ATP ratio, 10 to 90 percent, read only with no regenerating system), the '
              'productive fraction above the bound (log, 1.2 to 2.0) and the replicates'),
             ('literature/literature_coupling_atp_product_grader.py',
              'records the basal share only for two rates of one kind (RATE_UNIT_SCALE); a stated '
              'regenerating system answers the nucleotide supply before any number is read; either of the '
              'two reporter-capacity facts stated yes is enough; link_refs records which stated numbers a '
              'productive fraction rests on, and the grader works no link out'),
             ('literature/literature_coupling_atp_product_criteria.py',
              'seventeen questions; four reasons ending in _recorded_for_the_sheet (basal share, nucleotide '
              'consumed, link, replicates)'),
             ('literature/literature_coupling_atp_product_extraction.py',
              'the form keeps the productive fraction, the product per nucleotide and the nucleotides per '
              'product (a cost, normally above 1, pointing the other way from strength) apart, with the '
              'coefficient the reaction needs beside them, and works none out'),
             ('literature/literature_coupling_atp_product_record.py',
              'no amount or rate of the product side, only the nucleotide rate and the basal rate, so the '
              'link can only be stated or worked out from per-product numbers'),
             ('literature/literature_coupling_cofactor_product_grader.py',
              '_link and _product_per_cofactor: the link is worked out in the grader, in a fixed order '
              '(stated fraction; coefficient times the product per cofactor, which is the stated ratio, one '
              'over the cofactor per product, amount over amount, rate over rate inside one UNIT_SCALE '
              'family; the bare ratio when no coefficient is stated); a derived link keeps no spread, and a '
              'fraction made from a reported ratio and a stated coefficient is derived too and keeps none'),
             ('literature/literature_coupling_cofactor_product_converter.py',
              "takes the grader's one link without select_coupling_effect; a derived link has no variance; "
              'judges the no-substrate background (log of 1 / (1 - share), 0.10 to 0.90), the recovery of '
              'the product standard (two-sided log, 1.15 to 2.0), the link against the bound (linear, 1.15 '
              'to 2.0, for a bare ratio too) and the highest absorbance (stray-light bias at 1 percent, '
              'absorbance 1 to 3)'),
             ('literature/literature_coupling_cofactor_product_criteria.py',
              'eighteen questions; five numbers recorded for the sheet; the no-substrate question records '
              'the ratio of two rates of one family whatever its fact says, unless the control is stated as '
              'not done'),
             ('literature/literature_coupling_cofactor_product_extraction.py',
              'the link written four ways (fraction, product per cofactor, cofactor per product, the '
              "reaction's coefficient) kept apart, and the two sides asked as amounts and as rates; its "
              'instructions in literature_leaf_extraction.py say that a passage giving only one side, or '
              'both sides not tied to one reaction, reports no experiment of this kind'),
             ('literature/literature_coupling_cofactor_product_record.py',
              'UNIT_SCALE puts each amount and rate unit on the base unit of its family by exact factors; '
              'two sides meet only inside one family'),
             ('literature/literature_coupling_oxygen_product_grader.py',
              '_effect_candidates: the same arithmetic as the cofactor kind (UNIT_GROUPS, amounts before '
              'rates), with one adjustment: no ratio of the two sides is made when the paper says they were '
              'in different vessels or windows; a stated number stands in for its fact (electrode '
              'calibration, drift, no-substrate uptake, windows): a fact stated no conflicts, a stated '
              'number is recorded, otherwise the fact decides; a stated peroxide share supports the '
              'accounting and is judged by nothing; the productive fraction is recorded for the bound only '
              'when the coefficient is stated, so a stated fraction with no coefficient is not held against '
              'the bound'),
             ('literature/literature_coupling_oxygen_product_converter.py',
              'chooses between the two candidates with select_coupling_effect; a derived candidate has no '
              'variance; judges the air-saturated oxygen (log, full 180 to 400 uM, none at 90 and 900), the '
              'drift (5 to 80 percent) and the no-substrate uptake (10 to 90 percent) on the log of 1 / (1 - '
              'share), the productive fraction above the bound (log, 1.25 to 2.0) and the shorter window '
              'over the longer (log, 0.5 to 0.05); quote support is applied to each member verdict before '
              'the smallest degree is taken, where the other seven apply it once to the combined criterion; '
              'names analyte_preparation_ref and dataset_ref and sets the other two keys None, where the '
              "other seven pass the record's four references on as they are (the extraction leaves all four "
              'None, so the two come to the same)'),
             ('literature/literature_coupling_oxygen_product_criteria.py',
              'fourteen questions on the oxygen side, the product side and the link, and what is left '
              'unasked (the amounts, the peroxide share against the oxygen, the start times of the windows)'),
             ('literature/literature_coupling_oxygen_product_extraction.py',
              'the link written four ways kept apart, the two sides as amounts and rates with the length of '
              'each window, and the corrections each asked only as the percent the passage states'),
             ('literature/literature_coupling_oxygen_product_record.py',
              'the unit vocabularies of the two sides and of the corrections'),
             ('literature/literature_coupling_electron_balance_grader.py',
              '_balance and _electron_closure: both sides counted in micromoles by exact factors (a charge '
              'divided by the Faraday constant); the share is the stated one, else electrons per product '
              'times product over electrons delivered, worked out only when all three are stated; the '
              'background share is recorded unless the subtraction is stated not done'),
             ('literature/literature_coupling_electron_balance_converter.py',
              'a derived share has no variance; also fills the recovery role with the stated standard '
              'recovery and the attributed and total signal with the electrons in the product and the '
              'electrons delivered; judges the background (log of the net share 1 - b, 0.10 to 0.90), the '
              'closure above 1 (linear, 1.10 to 1.50) and the standard recovery (log of max(r, 1/r), 1/0.9 '
              'to 2.0)'),
             ('literature/literature_coupling_electron_balance_criteria.py',
              'seventeen questions; the only constants are exact unit factors (a percent, the SI prefixes, '
              'the Faraday constant)'),
             ('literature/literature_coupling_electron_balance_extraction.py',
              'the one share asked beside the three amounts it can be counted from, a charge kept in coulomb '
              'for code to convert, and look-alike controls asked apart (no enzyme, inactive enzyme, oxygen '
              'excluded, a route that bypasses the enzyme)'),
             ('literature/literature_coupling_electron_balance_record.py',
              'the quantities, the three plain choices kept for the reviewer and the fifteen facts'),
             ('literature/literature_coupling_isotope_label_grader.py',
              'works no link out; records the label purity, the control label over the test label, the label '
              'atoms found over those the reaction puts in, and the replicates; either control without a '
              'working enzyme stated as done is enough'),
             ('literature/literature_coupling_isotope_label_converter.py',
              'EFFECT_ORDER: the stated label incorporation, else the stated label retention, both carried '
              'as a productive fraction with no coefficient applied and a variance only from their own '
              'stated spread; judges the purity (linear in 1 / purity, 95 to 10 percent), the atoms found '
              "against the reaction's account (two-sided, 0.10 to 0.50) and the control against the test "
              '(linear, 0.05 to 1.0); reporter_specificity is not selected'),
             ('literature/literature_coupling_isotope_label_criteria.py',
              'thirteen questions; the controls that turn a mass shift into a flow through the claimed '
              'reaction (unlabelled run, back-exchange, label position) answer attribution_supported'),
             ('literature/literature_coupling_isotope_label_extraction.py',
              'the share written two ways (incorporation, retention of a double label) kept apart, the atom '
              'count of a labelled molecule kept apart from an average over all molecules, and four '
              'look-alike controls asked as separate facts'),
             ('literature/literature_coupling_isotope_label_record.py',
              'the record holds no criterion that rests on a choice; label source and readout are kept for '
              'the reviewer'),
             ('literature/literature_coupling_limiting_reagent_converter.py',
              '_candidate: each quantity is its stated field, else worked out from the measured equivalents '
              'per product (coefficient over e, one over e), so a derived productive fraction comes before a '
              'stated yield; a derived link carries the spread of e through the slope of its formula; judges '
              'the reagent left (linear, 5 to 50 percent), the excess (linear in 1 / fold, ten-fold to equal '
              'amounts), the measured equivalents against the coefficient on both sides (absolute log, 1.1 '
              'to 2.0) and the titration points (linear in count - 2, 5 to 2, never conflicting)'),
             ('literature/literature_coupling_limiting_reagent_grader.py',
              'completion is shown by either of two facts or measured as the share left; the measured '
              'equivalents over the coefficient are recorded only when both are stated, and a coefficient '
              'with nothing measured is supported'),
             ('literature/literature_coupling_limiting_reagent_criteria.py',
              'fifteen questions, six of them on whether the run ended where the limiting reagent alone set '
              'the product (completion, excess, no regeneration, the limiting amount verified, the '
              'equivalents against the coefficient, one mixture and one endpoint); no constant'),
             ('literature/literature_coupling_limiting_reagent_extraction.py',
              'the fraction, the yield over the reagent and the measured equivalents kept apart, and the '
              'measured equivalents never taken for the coefficient the equation expects; the share left may '
              'be 0'),
             ('literature/literature_coupling_limiting_reagent_record.py',
              'the three spellings of the ratio with their units and the facts that decide whether the run '
              'ended'),
             ('literature/literature_coupling_mass_balance_grader.py',
              '_closure: the stated closure, else the stated products total over the substrate consumed, '
              'else one minus the residual over it, each only inside one kind of unit (concentrations to nM, '
              'amounts to nmol) and the residual only below the consumed amount; the method recovery is a '
              'stated zero-time closure, else an internal standard stated as used, and anything else is '
              'unknown, never conflicting; either blank stated as done is enough'),
             ('literature/literature_coupling_mass_balance_converter.py',
              'a derived closure has no variance; fills the recovery role with the zero-time closure and the '
              'attributed and total signal with the products total and the substrate consumed when both are '
              'stated in one unit; judges the closure above 1 (linear, 1.10 to 1.50), the zero-time closure '
              '(linear distance from 1, 0.05 to 0.30) and the detection limit over the consumed amount '
              '(linear, 0.05 to 0.50)'),
             ('literature/literature_coupling_mass_balance_criteria.py',
              'fourteen questions; the coverage of the products and the loss of volatile or insoluble '
              'species catch the part missing from a low closure'),
             ('literature/literature_coupling_mass_balance_extraction.py',
              'the closure kept apart from the part not accounted for, from the recovery of a sample with no '
              'reaction and from the amounts it can be worked out from; the products total only when the '
              'passage states the sum'),
             ('literature/literature_coupling_mass_balance_record.py',
              'the balance basis (molar, carbon, nitrogen, mass) kept for the reviewer and judged by '
              'nothing'),
             ('literature/literature_coupling_uncoupling_byproduct_grader.py',
              '_uncoupled_share: the stated uncoupled fraction, else the by-product per cofactor over the '
              'by-product coefficient as the passage states it (for example one peroxide or two superoxide '
              'per NADPH; code holds no value for it); a ratio with no coefficient is no share; the '
              'accounting of the other loss routes is answered and also kept with its refs and support for '
              'the converter'),
             ('literature/literature_coupling_uncoupling_byproduct_converter.py',
              '_effect: the stated productive fraction, else one minus the uncoupled share, only when the '
              'paper states the by-product is the whole loss and the share is below 1; the spread of the '
              'number the effect came from is carried (divided by the coefficient for the ratio route); '
              'judges the blank (linear, 10 to 100 percent), the standard recovery (absolute log, 0.9 to '
              '0.5) and the uncoupled and the stated productive share above the bound (linear, 1.1 to 1.5)'),
             ('literature/literature_coupling_uncoupling_byproduct_criteria.py',
              'eighteen questions; five guard the by-product signal itself (a catalase or '
              'superoxide-dismutase control, reductants that give a signal, the by-product not lost in the '
              "mixture, a standard series, a recovery), since the by-product assay is the method's own "
              'reporter'),
             ('literature/literature_coupling_uncoupling_byproduct_extraction.py',
              'the productive share, the uncoupled share and the by-product per cofactor kept as three '
              'fields, the coefficient taken only when stated, and the model told never to take one minus a '
              'share'),
             ('literature/literature_coupling_uncoupling_byproduct_record.py',
              "no amounts of cofactor or by-product: the paper's own ratio or share is what is kept"),
             ('literature/literature_reaction_coupling_direction.py',
              'select_coupling_effect and coupling_strength, shared by all eight: the order and the anchors '
              'the effect is read against'),
             ('literature/literature_row_contract.py',
              'the unknown weights, the magnitude of evidence of each kind, COUPLING_STRENGTH_ANCHORS and '
              'COUPLING_EFFECT_ORDER, each with its reason beside it')),
 'shows': 'from function_library.literature import literature_coupling_cofactor_product_extraction as '
          'cofactor_form\n'
          'from function_library.literature import literature_coupling_oxygen_product_extraction as '
          'oxygen_form\n'
          'from function_library.literature import literature_coupling_uncoupling_byproduct_extraction as '
          'uncoupling_form\n'
          'from function_library.literature.literature_coupling_cofactor_product_grader import '
          'grade_coupling_cofactor_product\n'
          'from function_library.literature.literature_coupling_oxygen_product_grader import '
          'grade_coupling_oxygen_product\n'
          'from function_library.literature.literature_coupling_uncoupling_byproduct_grader import '
          'grade_coupling_uncoupling_byproduct\n'
          '\n'
          'def record_of(form, chunk, stated):\n'
          "    answer = {n: {'status': 'unavailable', 'value': None, 'quote': None, 'support': None, "
          "'reason': 'not_stated_in_passage', **({'unit': None} if n in form.UNITS else {})} for n in "
          'form.field_names()}\n'
          '    for name, value, quote, unit in stated:\n'
          "        answer[name] = {'status': 'stated', 'value': value, 'quote': quote, 'support': 'direct', "
          "'reason': None, **({'unit': unit} if name in form.UNITS else {})}\n"
          '    form.validate_answer(answer, chunk)\n'
          "    return form.record_from_answer(answer, chunk, 0, 'experiment', 'source', 'assertion')\n"
          '\n'
          "# Two amounts of one unit family and the reaction's coefficient: the form leaves the fraction "
          'unavailable, and the\n'
          '# grader works it out by exact arithmetic, marked derived, citing every field it rests on and '
          'carrying no spread.\n'
          "chunk = 'The enzyme used 100 uM NADPH and made 45 uM product. The reaction takes 2 NADPH per "
          "product.'\n"
          "record = record_of(cofactor_form, chunk, [('cofactor_consumed', 100.0, '100 uM NADPH', 'uM'), "
          "('product_formed', 45.0, '45 uM product', 'uM'),\n"
          "                                          ('stoichiometric_coefficient', 2.0, '2 NADPH per "
          "product', 'mol_per_mol')])\n"
          "link = grade_coupling_cofactor_product(record)['native']['link']\n"
          "print(record['quantities']['productive_fraction']['status'], link['quantity'], link['value'], "
          "link['origin'], link['sources'], link['spread'])\n"
          '\n'
          '# The same arithmetic on the two sides of an oxygen-uptake experiment, withheld once the paper '
          'says the sides came from different vessels.\n'
          "chunk = 'The enzyme consumed 100 uM O2 and made 95 uM product, measured in a separate vessel.'\n"
          "stated = [('oxygen_consumed', 100.0, '100 uM O2', 'uM'), ('product_formed', 95.0, '95 uM "
          "product', 'uM')]\n"
          'print(grade_coupling_oxygen_product(record_of(oxygen_form, chunk, '
          "stated))['native']['effect_candidates']['stoichiometric_ratio']['origin'])\n"
          "stated.append(('same_vessel', 'no', 'measured in a separate vessel', None))\n"
          'print(grade_coupling_oxygen_product(record_of(oxygen_form, chunk, '
          "stated))['native']['effect_candidates']['stoichiometric_ratio'])\n"
          '\n'
          "# A by-product per cofactor is no share until the paper's own coefficient is stated.\n"
          "chunk = 'Peroxide formed was 0.35 per NADPH consumed; one peroxide forms per NADPH when wholly "
          "uncoupled.'\n"
          "stated = [('byproduct_per_cofactor', 0.35, '0.35 per NADPH consumed', 'mol_per_mol')]\n"
          'print(grade_coupling_uncoupling_byproduct(record_of(uncoupling_form, chunk, '
          "stated))['reasons']['uncoupled_share'])\n"
          "stated.append(('byproduct_coefficient', 1.0, 'one peroxide forms per NADPH', 'mol_per_mol'))\n"
          'native = grade_coupling_uncoupling_byproduct(record_of(uncoupling_form, chunk, '
          "stated))['native']\n"
          "print(native['uncoupled_share'], native['uncoupled_share_source'])\n",
 'runs': 'python',
 'says': 'The point. A coupling experiment measures two sides of one reaction, something consumed (a '
         'cofactor, a nucleotide, oxygen, electrons, a limiting reagent, a substrate, a labelled source) and '
         "the claimed product, and its result is ONE number in the unit 'fraction' where larger is stronger: "
         "the productive fraction (the share of what was consumed that ends in the product, the reaction's "
         'own coefficient applied) or, when the paper gives no coefficient, the bare product per partner. '
         'The model that fills the form never works that number out. Code takes it as the paper states it, '
         'or works it out by exact arithmetic on numbers the paper states, marks it derived, cites the '
         'quotes of every field it rests on and gives it the weakest of their supports. It keeps a variance '
         'only when the paper states the spread of the very quantity it was made from, or of the one '
         'measured number it was made from by exact constants. Each number that says how far the link can be '
         'trusted is recorded by the grader and judged on the sheet side on the scale its own error follows, '
         'and how much an unstated check counts is set per method, heaviest on the control that would let '
         "the method's typical false positive through. Eight methods are built on this one pattern; what "
         'each adjusts, and when a designer wants that adjustment, is below.\n'
         'What all eight share. The form keeps every written form of the link in its own field, each '
         'description saying what it is not (a share, a product per partner, a partner per product), and '
         "keeps the reaction's coefficient, what the paper says the reaction takes, apart from any measured "
         'ratio where the kind asks for one: a reader mixes them up, and each is a different number. A '
         'number not stated is unavailable with its reason, never 0. The arithmetic lives in code because '
         'there it is exact, recorded as derived and can be followed to its quotes. Code divides two sides '
         'only inside one unit family (an amount by an amount, a rate by a rate of the same basis): a '
         'concentration is never set against an amount, nor a rate per mg against a rate per reaction, '
         'because the volume or the protein amount that would join them may not be stated. A value above 1 '
         'is never clipped: the effect keeps what the paper gives, the strength scale reads it at its strong '
         'end, and, in a kind that has a bound criterion on the link, that criterion judges that it passes '
         "what the reaction can make. When no link can be had, the experiment's own stated result (product "
         "formed above the paper's own control or detection limit, or none) stands, and as words alone "
         'counts less than a measured link. Where two look-alike controls or facts answer one question '
         '(nucleotide, isotope, limiting reagent, mass balance, by-product), either stated as done is '
         'enough; where two facts are conditions that must both hold (the matched mixture or preparation and '
         'the matched window or endpoint, read as one question in the electron, isotope, limiting, mass and '
         'by-product kinds), the shared rule needs both. Where a question reads a fact and a number (oxygen, '
         'cofactor, electron balance, limiting reagent), the fact stated no conflicts at once, a stated '
         'number is otherwise recorded for the sheet whatever the fact says, and with no number the fact '
         'decides; the nucleotide kind lets a stated regenerating system answer before any number is read, '
         'and the mass balance leaves a missing internal standard unknown, never conflicting, because an '
         "external calibration without one is usual and only leaves the recovery unshown. Every kind's "
         'default unknown weight (0.80, or 0.75 for the electron balance, the isotope label and the '
         'by-product kind) is below that of a direct readout (0.85): a link has two sides that must each be '
         'calibrated and matched, or, for the isotope label, an absolute share whose claim rests on controls '
         'a paper may not state.\n'
         'Variation one: where the link is worked out, and from what. Nucleotide to product (the converter '
         'here): in the converter, and only from per-product numbers (the coefficient over the nucleotides '
         'per product, the coefficient times the product per nucleotide, one over the nucleotides per '
         'product), because its form gathers no amounts of the product side; the cost per product is not a '
         'fraction (above 1 is the normal result, and larger means weaker) and enters only through the '
         'coefficient or as its reciprocal. Cofactor to product and oxygen to product: in the grader, from '
         'the stated ratio, its reciprocal, or the two sides (amounts first, then rates) inside one unit '
         'family, times the coefficient when it is stated. The oxygen kind adds one adjustment: it makes no '
         'ratio of the sides when the paper says they came from different vessels or windows, because the '
         'paper itself then says the two numbers do not belong together. Electron balance: in the grader, '
         'the electrons per product times the product formed over the electrons delivered, only when all '
         'three are stated, every amount in micromoles and a charge divided by the Faraday constant. Mass '
         'balance: in the grader, the stated products total over the substrate consumed, else one minus the '
         'stated residual over it (only when the residual is below the consumed amount). Limiting reagent: '
         'in the converter, from the measured equivalents per product e (coefficient over e, one over e); '
         'each quantity is its stated field or else its derived value, so a derived productive fraction '
         'comes before a stated yield. Isotope label: never; the share is read inside one spectrum, so there '
         'are no two sides to divide, and the stated incorporation comes before the stated retention of a '
         'double label, with no coefficient applied (the label atoms the reaction puts in are judged by '
         'their own question and never multiplied in). By-product (uncoupling): the grader assembles the '
         'uncoupled share (stated, or the by-product per cofactor over the stated by-product coefficient; a '
         'ratio with no coefficient is no share), and the converter takes the productive share as one minus '
         'it only when the paper states that the by-product is the whole loss and the share is below 1; '
         'without that statement another route (a water-forming oxidase route, a second by-product) would '
         'make the difference too large, and a computed zero is not the paper saying no product formed. A '
         'designer works a link out from the two sides when papers of the method often print only the sides; '
         'from per-product numbers only when the form has no sides to give; by difference only when the '
         'paper vouches that the measured loss is the whole loss; and never when the method reads its share '
         'directly.\n'
         'Variation two: whether a worked-out link keeps a spread. In every kind a stated link takes its own '
         'stated spread: a standard error squared, a standard deviation squared over the replicate count '
         'only when the replicates verdict is supported, a confidence interval not converted. A link worked '
         'out from two measured sides (cofactor, oxygen, electron balance, mass balance) has no variance, '
         'with its reason, because its spread would need the spreads of both sides, which the passage does '
         "not give. A link worked out from one measured number and exact constants carries that number's "
         'spread: through the derivative of its formula (nucleotide kind: coefficient times spread over the '
         'cost squared; limiting reagent: coefficient over e squared, or one over e squared), or unchanged, '
         "since one minus a number has that number's spread (by-product kind; for the ratio route the spread "
         'is divided by the coefficient). The cofactor and oxygen kinds also leave a fraction made from a '
         'reported ratio and a stated coefficient without a spread, where the nucleotide kind carries the '
         "ratio's spread times the coefficient. A carried spread lowers the strength through its relative "
         'size, which matters most for a difference of two near-equal shares (0.95 uncoupled leaves 0.05 '
         'productive).\n'
         'Variation three: which side of the bound is judged. Six kinds judge the link only above 1: a low '
         'value is the strength of the effect, which the strength scale reads, never a failed experiment. '
         'The scale is the log where the errors of two calibrated sides multiply (nucleotide 1.2 to 2.0, '
         'oxygen 1.25 to 2.0 on the productive fraction) and linear where the errors of counts or species '
         'add (electron balance and mass balance 1.10 to 1.50); the cofactor kind is linear from 1.15 to 2.0 '
         'on whichever link it has, and the by-product kind linear from 1.1 to 1.5 on both the uncoupled '
         'share and a stated productive share. The limiting-reagent kind judges both sides: the measured '
         "equivalents over the paper's coefficient on the absolute log, full within 1.1 and conflicting at a "
         'factor 2, because at a run that truly ended the coefficient is the expected answer and more '
         'reagent used per product is a side use of the reagent or another reaction. The isotope kind has no '
         "share bound; it judges the label atoms found against the reaction's account on both sides (full to "
         '0.10, conflicting at 0.50), since atoms are whole numbers fixed by the mechanism. A designer '
         "judges a low value only where the method's own conditions make the full value the expected one.\n"
         'Variation four: the numbers that say how far the link can be trusted, each on the scale its error '
         'follows. A background, drift or uncoupled turnover taken off a gross signal magnifies the error of '
         'the net by 1 / (1 - share), so its degree is linear in the log of that (cofactor no-substrate rate '
         'and electron background 0.10 to 0.90; oxygen drift 5 to 80 percent, oxygen without substrate 10 to '
         '90 percent); where the net share or the signal-to-noise falls in proportion the degree is linear '
         'in the share (nucleotide basal share 0.10 to 1.0; by-product blank 10 to 100 percent); a control '
         'read against the test biases the share by its ratio, linear (isotope 0.05 to 1.0). A recovery of a '
         'standard misleads alike when low or high, so it is two-sided: on the log where the error '
         'multiplies the link (cofactor 1.15 to 2.0, electron 0.9 to 1.1 full and 2.0 none, by-product 0.9 '
         'to 0.5 with its mirror 2), linear for the closure of a sample with no reaction (mass balance 0.05 '
         'to 0.30 from 1). The rest are particular to one method: the share of nucleotide consumed with no '
         'regenerating system (log of the ADP to ATP ratio, 10 to 90 percent), the highest absorbance '
         '(stray-light bias, 1 to 3), the air-saturated oxygen (log, full 180 to 400 uM), the window ratio '
         '(log, 0.5 to 0.05), the label purity (linear in 1 / purity, 95 to 10 percent), the reagent left (5 '
         'to 50 percent), the excess (1 / fold, ten-fold to equal), the titration points (count - 2, from 5 '
         'to 2, never conflicting, since a short titration is weaker evidence and not evidence against), the '
         'detection limit over the consumed amount (0.05 to 0.50). The replicates are the same in all eight: '
         "min(1, sqrt(n / 3)) with independence stated yes, unknown when not stated, the grader's "
         'conflicting when stated no, never conflicting for a short count.\n'
         'Variation five: which unstated check counts most, and the magnitude of evidence. The heaviest '
         "weight falls on what lets the method's typical false positive through. Oxygen to product 0.80 by "
         'default, product identity 0.55 (the product inferred from the uptake); by-product 0.75, product '
         'measured too 0.55 and the other loss routes 0.60; electron balance 0.75, oxygen excluded and the '
         'mediator bypass 0.60 (electrons reaching the product without the enzyme make the share real but '
         "not the enzyme's); isotope label 0.75, the unlabelled, back-exchange and position controls 0.65 "
         '(label exchanged in from water looks like flow), while its matched runs weigh only 0.80 because '
         'the label ratio is read inside one spectrum; nucleotide 0.80, matched mixture and window 0.65, the '
         'basal rate 0.70; cofactor 0.80, identity and matched sides 0.65; limiting reagent 0.80, matched '
         'end, identity and side use of the reagent 0.70; mass balance 0.80, identity and matched sides '
         '0.70. The weight of the match of two sides is heaviest where the link is a ratio of two separately '
         'calibrated amounts and lightest where it is read inside one measurement. Magnitudes: 1.3 for '
         'cofactor and mass balance (the product identified and quantified in the same samples), 1.2 for '
         'nucleotide, oxygen and limiting reagent, 1.0 for electron balance and isotope label (direct for '
         'the route, silent on which catalyst or how much), 0.6 for the by-product kind (the product is not '
         'identified by the method).\n'
         "Where the sheet's roles differ. The electron and mass balances also fill the recovery role (the "
         'standard recovery; the zero-time closure) and the attributed and total signal (the electrons in '
         'the product and those delivered; the stated products total and substrate consumed in one unit); '
         'the other six leave those roles null with a reason. reporter_specificity asks what else used the '
         "partner: the basal hydrolysis and the reporter's capacity, the no-substrate oxidation, oxygen "
         'excluded and the bypass, the no-substrate uptake and the peroxide, the by-product controls, and '
         'for the limiting reagent the no-substrate control (it has no reporter, but its reagent can be used '
         'by the enzyme with no substrate); the isotope and mass kinds do not select it. The oxygen '
         'converter applies quote support to each member verdict before the smallest degree; the other seven '
         'apply it once to the combined criterion.\n'
         'Fixed numbers. The ends of every scale, the replicate minimum 3, the unknown weights and the '
         'magnitudes are settings inside scoring code, each a named constant with its reason beside it and '
         'marked for an expert to confirm; they trade how strictly each quality is graded, and no choice of '
         'an Episode turns on them. 100 for a percent, the unit factors, the SI prefixes and the Faraday '
         'constant are exact by definition.',
 'leads_to': (('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'why the productive fraction is taken as the effect before the bare ratio, and how its '
               'strength is read on its own scale'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'the assembly every converter shares: the criteria map, the effect and its variance, the '
               'empty roles with their reasons'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'why each recorded number is judged against a researched value made gradual'),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'how the unknown weight of each kind and criterion is set'),
              ('literature/lessons/literature_quote_support/apply_support/how_directly_a_quote_states_a_value_is_kept_unjudged_by_the_grader_and_lowers_only_the_degree_on_the_sheet.py',
               'how the weakest quote support of a worked-out link lowers a degree and never a status'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "the whole scoring of a document this converter is one step of: each kind's grader, then its "
               'converter through one table, then who was measured and what was asked, the direction by '
               'class, the rows, the score and the credit'))}
