LESSON = {'topic': 'The picture a model reads is a derived copy of a stored image, and it is checked against the '
          'stored records, never against what a caller or a model says, when it is made, when the host '
          'selects it and when it is attached',
 'use_when': "an Episode's model is to look at the pixels of an image that is evidence (a gel, a plot, a "
             'micrograph, a rendered page) and a later reader must be able to say exactly what picture it '
             'was shown: making the view a model is given from a stored file, checking that a derived file '
             'is what its record says, and attaching it to the model call so that nothing the model writes '
             'can choose another file',
 'files': ('task.py',),
 'with': ('view_metadata', 'visual_input', 'resolve_image_input'),
 'says': 'A model never reads a stored image file directly. It reads a derived picture: one chosen frame '
         'written as a new PNG beside the untouched original. Every hand-on of that picture is checked by '
         'code, and every check compares stored records with one another and with the pixels; none takes the '
         'word of the caller or of the model. There are three checks in this file, one at each hand-on, and '
         'the store adds a fourth when the record is written.\n'
         '1. Made (prepare_image). It decodes the one frame the caller chose and writes it as a PNG. Nothing '
         'that changes what the model sees happens quietly: a frame outside the image is refused with the '
         'frame count (image_frame_outside_source); a file that does not decode is refused '
         '(source_not_decodable_image); a mode PNG cannot hold is refused with the one conversion on offer, '
         "'rgb' (image_mode_requires_explicit_conversion), which the caller must then ask for and which is "
         'recorded as colour_conversion. Writing without error is not taken as proof that the pixels are the '
         "same, because (the code's comment) native PNG encoding can silently clamp 32-bit integer pixels: "
         "when no conversion was asked for, the PNG is opened again, brought back to the frame's mode, and "
         'the SHA-256 of its pixel bytes must equal that of the frame (for a palette image the RGBA '
         'renderings must also agree), or it is refused (image_pixels_not_preserved_in_png), again naming '
         "'rgb'. When 'rgb' was asked for the comparison is not made, because the change is the request. The "
         'PNG is written in a scratch folder of the store that is removed when the block ends; it outlives '
         'that folder only as the artifact stored from it before the block closes. The record it returns '
         'says what was done and what was not: original and new artifact, native format and modes, frame and '
         'frame count, width and height, the conversion, Pillow and its version, and geometric transform '
         "'identity', contrast transform 'identity', orientation 'stored_pixel_axis_no_exif_rotation'. The "
         "module's docstring draws the boundary: it decodes a chosen frame and neither reads what the "
         'picture shows nor chooses another image, frame, region or reading; resizing, contrast and cropping '
         'are not offered. What the picture shows is for the model that looks at it.\n'
         '2. Selected (view_metadata, and visual_input, which is the same check under the name the host '
         'calls). A view is accepted only when each link of its chain agrees, and the first that does not is '
         'named: the view was made by a tool (native_image_view_required); its source was made by a tool '
         "with provider 'image.view' (native_image_view_source_required); its representation is this "
         "module's 'selected_native_image_frame', the module's VERSION, so a view made under another version "
         'of this module is not read as one of this (image_view_representation_mismatch); the original '
         'source it names holds the very artifact the view says it came from '
         '(image_original_source_mismatch); and the display artifact it names is the one its own source '
         'holds (image_display_source_mismatch). Identity is kept by agreement between separately stored '
         'records: the view names the original and the picture, the source names the picture, the original '
         "source names the original, so a swapped or forged link breaks one equality. The code's comment "
         'says why the MIME label is not checked: artifacts identify bytes, so PNG bytes first stored as '
         'opaque material keep their first MIME label, and it is decoding, not the label, that establishes '
         "the display representation (the store's check below carries the same comment; the decoding is done "
         'there and at step 3, each requiring a PNG of the recorded size).\n'
         '3. Attached (resolve_image_input). Its docstring: it resolves only an actual view selection, not '
         'arbitrary paths or source JSON. It rebuilds the view from the store by its id, running the chain '
         'check of step 2 again, and requires the canonical text of the selection to equal that of the '
         'stored view exactly (image_input_selection_mismatch), so a selection that differs from the stored '
         'view in any field, or carries an extra one, is refused. It copies the image artifact into a '
         'scratch folder of the running call (removed when the call ends), requires it to decode as a PNG of '
         "exactly the recorded width and height (image_display_dimensions_mismatch), and returns {'type': "
         "'localImage', 'path': <absolute path>}: a path the host has just made, never one that came from "
         'the model. The recorded size is also what bounds a region the model later cites.\n'
         "When the 'image_view' record is written, the store checks it too: besides the source and original "
         "links of step 2, the source's parent is exactly the original source, the metadata kept as the "
         "source's request artifact equals the view field for field, the source's version is the Pillow "
         'version recorded, the frame is below the frame count, and the stored PNG has the recorded size. So '
         'the view is checked when it is made, when it is kept, and again when it is selected and when it is '
         'attached, each time against what is stored.\n'
         'The design for a designer of another task: where a model reads a derived artifact (a rendered '
         'page, a cropped region, a converted file) as evidence, write it as a new artifact beside the '
         'original, let every change of representation be refused or explicitly asked for and recorded, '
         'prove that an unchanged representation really is unchanged by comparing the content after a round '
         'trip, keep identity as equalities between separately stored records, and let only host code turn a '
         'stored record into an attachment, re-checking it at that moment. The model chooses what to look at '
         "(source, frame, whether to convert) through the tool's arguments; it never supplies a path, a hash "
         'or a record that becomes what it is shown.\n'
         'Fixed numbers: frame 0 is the default, the only frame of a single-image file; PNG is the one '
         "output format; 'rgb' is the one conversion; image.png and selected.png are scratch file names and "
         "'localImage' is the form the model call takes. None takes a decision from an Episode: the Episode "
         'chooses the frame and the conversion, and these are defaults and the forms the tools use.',
 'shows': 'import contextlib, io, pathlib, tempfile\n'
          'from PIL import Image\n'
          'from function_library.findings.image_evidence import prepare_image\n'
          'from function_library.records.sequence_homology_evidence_domain import ContractError\n'
          '\n'
          "class Store:  # a stand-in holding one source whose artifact is 'artifact:0'\n"
          '    def __init__(self, folder):\n'
          '        self.folder, self.held = pathlib.Path(folder), {}\n'
          '    def put(self, data):\n'
          "        ref = f'artifact:{len(self.held)}'; self.held[ref] = data; return ref\n"
          '    def require(self, ref, kinds):\n'
          "        return {'artifact_ref': 'artifact:0'}\n"
          '    def open_artifact(self, ref):\n'
          '        return io.BytesIO(self.held[ref])\n'
          '    @contextlib.contextmanager\n'
          '    def scratch(self, name):\n'
          '        with tempfile.TemporaryDirectory(dir=self.folder) as path:\n'
          "            yield type('Scratch', (), {'path': pathlib.Path(path)})()\n"
          '    def artifact_file(self, path, media_type):\n'
          '        return self.put(pathlib.Path(path).read_bytes())\n'
          '\n'
          'def stored(image):\n'
          "    buffer = io.BytesIO(); image.save(buffer, format='TIFF'); return buffer.getvalue()\n"
          '\n'
          'with tempfile.TemporaryDirectory() as folder:\n'
          '    store = Store(folder)\n'
          "    store.put(stored(Image.new('I', (4, 3), 100_000)))  # 32-bit pixels above what a PNG holds\n"
          '    try:\n'
          "        prepare_image(store, 'source:0')\n"
          '    except ContractError as refused:\n'
          "        print('preserve refused:', refused)  # image_pixels_not_preserved_in_png\n"
          "    view = prepare_image(store, 'source:0', colour_conversion='rgb')\n"
          "    print(view['selected_mode'], '->', view['display_mode'], view['colour_conversion'])  # I -> "
          'RGB rgb\n'
          "    store.held.clear(); store.put(stored(Image.new('L', (4, 3), 7)))\n"
          "    view = prepare_image(store, 'source:0')\n"
          "    print(view['display_mode'], view['geometric_transform'], view['orientation'])  # L identity "
          'stored_pixel_axis_no_exif_rotation\n',
 'runs': 'python',
 'seen_in': (('findings/image_evidence.py',
              'the whole of this lesson: prepare_image makes the view and proves the round trip; '
              'view_metadata (and visual_input, the same check) accepts it only when its records agree; '
              'resolve_image_input attaches only the exact stored selection whose PNG has the recorded size'),
             ('tools/sequence_homology_evidence_tools.py',
              "the image.view operation calls prepare_image with the model's arguments (source_ref, frame, "
              "colour_conversion 'preserve' or 'rgb'), registers a tool-made source of provider 'image.view' "
              'whose parent is the original and whose request artifact is the canonical record, and stores '
              "the 'image_view' record; right after it the host alone sets visual_inputs from visual_input; "
              "ToolRegistry.resolve_image_input passes a scratch folder of the running call to this module's "
              'resolve_image_input'),
             ('gene_annotation_episode/state.py',
              "the check when an 'image_view' record is written: parent source, metadata equal to the "
              "source's request artifact, software version, frame below frame count, PNG of the recorded "
              'size'),
             ('records/sequence_homology_evidence_domain.py',
              "the 'image_view' record schema: the const representation, the 'identity' transforms and the "
              "'preserve' or 'rgb' enum are the fields prepare_image fills")),
 'leads_to': (('findings/lessons/image_evidence/visual_input/an_image_reaches_the_model_only_through_the_tool_that_made_its_view_and_a_region_it_cites_is_checked_against_that_view.py',
               'the whole path these checks are steps of, through to the region the model cites and how the '
               'store checks it against the view'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/a_source_or_an_image_view_is_used_only_if_inside_the_scope_in_the_pages_lineage_and_made_by_the_tool_for_this_episode.py',
               'how a saved sheet later takes only views a tool made inside its scope, each tied back to the '
               'original by its own records and hashes'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/read_relative_signal_source_inputs/a_printed_figure_value_is_read_from_the_episodes_own_view_by_authenticating_the_region_and_parsing_the_literal.py',
               "how a later reader proves a view's pixels and a cited region again from the bytes, while the "
               'number the model typed from the picture stays its interpretation'))}
