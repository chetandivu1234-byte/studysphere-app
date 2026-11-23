"""python-for-android build hook for StudySphere.

python-for-android packs the app into a tar archive that is unpacked on the
phone at first launch. Two limits of that mechanism break this app's Hindi
book files:

  * the archive is written in USTAR format, which rejects file names longer
    than 100 bytes (a Hindi chapter title easily exceeds that in UTF-8);
  * the Java unpacker reads file names one byte per character, so any
    non-English name is garbled when it is written to the phone.

This hook runs just before the APK is packaged and patches the generated
build so that the archive uses GNU long names and the unpacker reads names
as UTF-8 and understands those long-name records.

It also keeps the books out of that first archive. Unpacking 250 MB of PDFs
there made the first launch sit on a still logo for 10-15 seconds. The books
go into a second archive (assets/books.tar) that the app unpacks itself, in
the background, while its opening animation is already playing.

Enabled from buildozer.spec with:  p4a.hook = p4a_hook.py
"""
import gzip
import json
import os
import shutil
import tarfile
from os.path import join

JTAR_DIR = join('src', 'main', 'java', 'org', 'kamranzafar', 'jtar')
MARKER = 'StudySphere patch'

PARSE_NAME_ANCHOR = (
    'public static StringBuffer parseName(byte[] header, int offset, int length) {'
)
PARSE_NAME_PATCH = '''public static StringBuffer parseName(byte[] header, int offset, int length) {
		// StudySphere patch: decode names as UTF-8 instead of one byte per char.
		int end = offset;
		int max = offset + length;
		while (end < max && header[end] != 0) {
			end++;
		}
		return new StringBuffer(new String(header, offset, end - offset,
				java.nio.charset.StandardCharsets.UTF_8));
	}

	private static StringBuffer parseNameLegacy(byte[] header, int offset, int length) {'''

NEXT_ENTRY_ANCHOR = 'public TarEntry getNextEntry() throws IOException {'
NEXT_ENTRY_PATCH = '''public TarEntry getNextEntry() throws IOException {
		// StudySphere patch: support GNU long-name ('L') records.
		TarEntry entry = getNextRawEntry();
		if (entry != null && entry.getHeader().linkFlag == (byte) 'L') {
			int size = (int) entry.getSize();
			byte[] nameBuf = new byte[size];
			int got = 0;
			while (got < size) {
				int res = read(nameBuf, got, size - got);
				if (res < 0) {
					break;
				}
				got += res;
			}
			int end = 0;
			while (end < got && nameBuf[end] != 0) {
				end++;
			}
			String longName = new String(nameBuf, 0, end,
					java.nio.charset.StandardCharsets.UTF_8);
			entry = getNextRawEntry();
			if (entry != null) {
				entry.getHeader().name = new StringBuffer(longName);
				entry.getHeader().namePrefix = new StringBuffer();
			}
		}
		return entry;
	}

	private TarEntry getNextRawEntry() throws IOException {'''

TAR_FORMAT_ANCHOR = 'format=tarfile.USTAR_FORMAT'
TAR_FORMAT_PATCH = 'format=tarfile.GNU_FORMAT'  # StudySphere patch


def _patch(path, anchor, replacement, marker):
    with open(path, encoding='utf-8') as fh:
        text = fh.read()
    if marker in text:
        return
    if text.count(anchor) != 1:
        raise RuntimeError(
            'p4a_hook: cannot patch {} (expected text not found). '
            'python-for-android has changed; update p4a_hook.py.'.format(path))
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(text.replace(anchor, replacement))
    print('p4a_hook: patched ' + path)


BOOK_FOLDERS = (('Assets', 'Books'), ('Assets', 'CBSE Solutions'))
_STATE = {}

EXTRACT_FILE = join('src', 'main', 'java', 'org', 'renpy', 'android', 'AssetExtract.java')


def _private_dir(toolchain):
    """The folder holding the app's files that are about to be packaged."""
    args = list(getattr(toolchain.args, 'unknown_args', None) or [])
    for index, value in enumerate(args):
        if value == '--private' and index + 1 < len(args):
            return args[index + 1]
        if value.startswith('--private='):
            return value.split('=', 1)[1]
    raise RuntimeError('p4a_hook: could not find the --private folder')


def _stage_books(toolchain):
    """Move the book folders out of the app files, into a staging folder."""
    private = _private_dir(toolchain)
    staging = os.path.abspath('_studysphere_books')
    shutil.rmtree(staging, ignore_errors=True)
    info = join(private, 'books_bundle.json')
    has_pdfs = any(
        name.lower().endswith('.pdf')
        for parts in BOOK_FOLDERS
        for _root, _dirs, names in os.walk(join(private, *parts))
        for name in names)
    if not has_pdfs:
        # Online build: only covers are bundled, nothing worth a second archive.
        if os.path.isfile(info):
            os.remove(info)
        return
    total = count = 0
    for parts in BOOK_FOLDERS:
        source = join(private, *parts)
        if not os.path.isdir(source):
            continue
        target = join(staging, *parts)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        shutil.move(source, target)
        for root, _dirs, names in os.walk(target):
            for name in names:
                total += os.path.getsize(join(root, name))
                count += 1
    if count:
        with open(info, 'w', encoding='utf-8') as fh:
            json.dump({'bytes': total, 'files': count}, fh)
        _STATE['staging'] = staging
        _STATE['assets'] = os.path.abspath(join('src', 'main', 'assets'))
        print('p4a_hook: staged {} book files ({} MB)'.format(count, total // 1000000))
    elif os.path.isfile(info):
        os.remove(info)


def after_apk_build(toolchain):
    """The app archive exists now: add the books as their own archive."""
    staging = _STATE.get('staging')
    if not staging:
        return
    target = join(_STATE['assets'], 'books.tar')
    with gzip.GzipFile(target, 'wb', compresslevel=1, mtime=0) as zipped:
        with tarfile.open(fileobj=zipped, mode='w', format=tarfile.GNU_FORMAT) as archive:
            for root, dirs, names in os.walk(staging):
                dirs.sort()
                for name in sorted(dirs) + sorted(names):
                    path = join(root, name)
                    archive.add(path, os.path.relpath(path, staging).replace(os.sep, '/'),
                                recursive=False)
    shutil.rmtree(staging, ignore_errors=True)
    print('p4a_hook: wrote ' + target)


def before_apk_build(toolchain):
    # Runs with the distribution directory as the current directory.
    _stage_books(toolchain)
    # Let the app call the unpacker itself: compare the text, not the object.
    _patch(EXTRACT_FILE, 'if (method == "private") {', 'if ("private".equals(method)) {',
           '"private".equals(method)')
    _patch(EXTRACT_FILE, '} else if (method == "pybundle") {', '} else if ("pybundle".equals(method)) {',
           '"pybundle".equals(method)')
    _patch(join(JTAR_DIR, 'TarHeader.java'),
           PARSE_NAME_ANCHOR, PARSE_NAME_PATCH, MARKER)
    _patch(join(JTAR_DIR, 'TarInputStream.java'),
           NEXT_ENTRY_ANCHOR, NEXT_ENTRY_PATCH, MARKER)
    _patch('build.py', TAR_FORMAT_ANCHOR, TAR_FORMAT_PATCH, 'tarfile.GNU_FORMAT')
