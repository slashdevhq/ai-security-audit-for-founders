#!/usr/bin/env python3
"""Look for passwords and keys in one folder that you choose. Read-only, offline, no installs.

    python3 scan.py path/to/folder

It prints the file, the line and the type of secret, never the text it found inside the file.
It hides file names that look like they hold a secret, but it can't recognize every one. It changes nothing.
"Nothing found" is not an all-clear: it can't read every kind of file, and it misses things.

Exit codes: 0 = nothing found, 1 = something to look at, 2 = could not run or finish.
"""
import argparse
import base64
import bisect
import csv
import json
import os
import re
import stat
import sys
import unicodedata
from collections import namedtuple

MAX_BYTES = 5_000_000
MAC_DATA = "/System/Volumes/Data"
SHOW_SKIPPED = 10  # names shown for each reason, unless --all is used

Finding = namedtuple("Finding", "group file line what")
GROUPS = {
    "likely": "LIKELY A PASSWORD OR KEY",
    "maybe": "MAYBE A PASSWORD OR KEY",
    "example": "LOOKS LIKE AN EXAMPLE, SO CHECK QUICKLY",
}

SKIP_DIRS = {"node_modules": "downloaded code", "site-packages": "downloaded code", ".venv": "downloaded code",
             "venv": "downloaded code", "__pycache__": "temporary files"}

# Files this scanner can't look inside. The reason is shown to the person.
UNREADABLE = {
    "Word or other document": ".doc .docx .docm .odt .pages .epub",
    "PDF": ".pdf",
    "spreadsheet": ".xls .xlsx .xlsm .xlsb .ods .numbers",
    "presentation": ".ppt .pptx .odp .key",
    "image or design file": ".png .jpg .jpeg .gif .webp .heic .heif .bmp .tif .tiff .ico .psd .ai .sketch .fig",
    "audio or video": ".mp3 .m4a .wav .mp4 .mov .avi .mkv .webm",
    "compressed file": ".zip .gz .tgz .bz2 .xz .7z .rar .tar .dmg .iso .jar",
    "database or mailbox": ".sqlite .sqlite3 .db .mdb .accdb .pst .ost .olm",
}
UNREADABLE = {ext: reason for reason, names in UNREADABLE.items() for ext in names.split()}
# Files that hold keys by design. Finding one is worth a look, even unopened.
VAULTS = {".kdbx": "Password manager file", ".1pux": "Password manager export", ".1pif": "Password manager export",
          ".p12": "Certificate and key file", ".pfx": "Certificate and key file", ".jks": "Key file", ".keystore": "Key file"}

KNOWN = [
    ("Stripe secret key", r"\b[sr]k_(?:live|test)_\w{10,}"),
    ("Stripe webhook secret", r"\bwhsec_[\w+/=]{16,}"),
    ("Shopify token", r"\bshp(?:at|ca|pa|ss|ua)_[A-Fa-f0-9]{32}"),
    ("Supabase secret key", r"\bsb_secret_[\w-]{10,}"),
    ("Anthropic API key", r"\bsk-ant-[\w-]{16,}"),
    ("OpenAI-style API key", r"\bsk-(?!ant-)(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,}"),
    ("AWS access key", r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    ("GitHub token", r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,})"),
    ("GitLab token", r"\bglpat-[\w-]{20,}"),
    ("npm token", r"\bnpm_[A-Za-z0-9]{36}"),
    ("Slack token", r"\bxox[abeprs]-[\w-]{20,}"),
    ("Slack webhook address", r"hooks\.slack\.com/services/T\w{6,}/B\w{6,}/\w{16,}"),
    ("SendGrid key", r"\bSG\.[\w-]{16,}\.[\w-]{30,}"),
    ("Mailchimp key", r"\b[0-9a-f]{32}-us\d{1,2}\b"),
    ("HubSpot token", r"\bpat-(?:na|eu|ap)\d-[0-9a-f-]{36}"),
    ("Airtable token", r"\bpat[A-Za-z0-9]{14}\.[0-9a-f]{64}"),
    ("Google API key", r"\bAIza[\w-]{35}"),
    ("Google client secret", r"\bGOCSPX-[\w-]{20,}"),
    ("Private key", r"-----BEGIN (?:[A-Z]{1,12} ){0,3}PRIVATE KEY(?: BLOCK)?-----"),
    ("Web address with a password in it", r"\b[a-z][a-z0-9+]{1,20}://[^\s:/@'\"<>]{0,200}:[^\s@/'\"<>]{3,300}@[\w.-]+"),
]
KNOWN = [(label, re.compile(pattern)) for label, pattern in KNOWN]
MAYBE_ONLY = {"Google API key": "Google API key. Some are public on purpose, so check what it can do"}
JWT = re.compile(r"(?<![\w-])eyJ[\w-]{10,2000}\.(eyJ[\w-]{10,4000})\.[\w-]{10,2000}")

# A word such as "password", then a separator, then a value on the same line.
PASSWORDS = r"pass(?:word|wd|phrase|code|wort)|(?<![a-z])(?:pass|pw)(?![a-z])|pwd|kennwort|contrase(?:ñ|n)a|senha|mot de passe"
PASSWORD_WORD = (r"(?:" + PASSWORDS +
                 r"|secret|(?:api|access|auth|private|secret|account|encryption|signing)[ _-]?key|token)\d{0,2}(?:_\w{1,20})?")
GAP = r"[^\S\n]{0,5}"
VALUE = r"([^\s\"'`,;<>|]{6,200})"
WRITTEN_DOWN = "Looks like a written-down password or key"
NAMED = [(re.compile(r"(?i)" + pattern), what) for pattern, what in [
    (PASSWORD_WORD + r"[\"'`*\])]{0,4}(?:[^\S\n]?\([^)\n]{1,30}\))?" + GAP + r"(?:=>|->|:=|[:=|>]|\bis\b|\s-\s)" + GAP + r"[\"'`*]{0,3}" + VALUE, WRITTEN_DOWN),
    (r"_(?:password|pass|key|salt|secret|token)['\"]" + GAP + "," + GAP + r"['\"]([^'\"\n]{6,200})['\"]", WRITTEN_DOWN),  # define('DB_PASSWORD', '...')
    (r"--(?:password|token|secret|api-key)[ =]" + VALUE, "Password or key inside a command"),
    (r"\bcurl\b[^\n]{0,200}?\s-u\s{1,3}[\"']?[^\s:\"']{1,60}:" + VALUE, "Password or key inside a command"),
    (r"[?&](?:key|token|api_?key|password|secret|access_token|sig)=([^\s&\"'<>]{10,200})", "Key inside a web address"),
    (r"\b(?:login|username|account)\b[^\n:=]{0,20}[:=]" + GAP + r"[^\s/]{1,60} / " + VALUE, "Looks like a login with a password"),
    (PASSWORD_WORD + GAP + r"[:=][^\S\n]{0,3}[>|]?-?" + GAP + r"\n[^\S\n]{0,12}([^\s:=/<>]{8,100})(?=[^\S\n]*(?:\n|$))", WRITTEN_DOWN),  # value on the next line
    (r"(?<![\w-])(?:bearer|basic)\s{1,3}([\w.+/=-]{16,400})", "Looks like a login token"),
]]
# In notes, a password can be plain letters. In code, that is nearly always a name instead.
NOTE_TYPES = {"", ".txt", ".md", ".log", ".text"}
PLAIN_WORD = re.compile(r"(?im)\b(?:password|passwd|pwd|pw|passwort|contraseña)" + GAP + r"[:=]" + GAP + r"([^\W\d_]{8,40})[^\S\n]*$")
NOT_A_PASSWORD = {"required", "optional", "disabled", "undefined", "password", "username", "unchanged", "incorrect", "redacted", "protected"}
EXAMPLE = re.compile(r"(?i)x{5,}|\*{3,}|\.\.\.|your[_-]?(?:key|token|secret|api|password)|example|placeholder|changeme|change[_-]me"
                     r"|replace[_-]?(?:me|with|this)|dummy|user:pass(?:word)?@|:password@")
CODE_VALUE = re.compile(r"(?i)[$({\[]|[.~]{0,2}/[^/\s]+/|process\.|import\.meta|os\.|env[.\[]|self\.|this\.|https?:|pk_|sb_publishable_|(?:true|false|null|none|string|undefined|required|optional)\b")
PASSWORD_COLUMN = re.compile(r"(?i)^(?:login[ _-]?)?(?:passwords?|passwort|passcodes?|passphrase|pass|pwd|pw|passwd|kennwort|contraseña|senha|mot de passe|pin)$")

# File and folder names can hold a secret too, so they are checked before printing.
# A name with one of these words is hidden, unless every other word in it is an ordinary one, as in "password-reset".
# It's only reported as a finding when a word with a digit or symbol follows, so "boarding pass" is hidden but not reported.
NAME_WORDS = PASSWORDS.replace(" ", r"[\W_]+") + r"|secret(?!ar)|credential|(?<![a-z])creds(?![a-z])|wi-?fi|(?<![a-z])codes(?![a-z])"
NAME_PASSWORD = re.compile(r"(?i)(?:" + NAME_WORDS + r")(?:s(?![a-z]))?")
LIKE_A_PASSWORD = re.compile(r"[\d!@#$%^&*?~+=]")
NAME_KEY = re.compile(r"(?i)(?:(?<![a-z])(?:login|pin|key)|token)s?(?![a-z])[\W_]*(?=.*\d)[^\W_]")  # weaker words need a digit after them
ORDINARY = set("""a an and api app auth button change changed changes check checker client code component config confirm controller
    create css docs edit email error expired field for forgot form generator guide hash hashed hasher hashing help helper helpers hide
    how html index input lib link list login manager message modal model module new of old page policy prompt provider request required
    reset rule rules schema screen server service set setup show spec store strength template test tests the to type types update
    updated user util utils validate validation validator view web""".split())
TEXT_TYPES = set(""".txt .md .log .text .csv .tsv .json .js .mjs .ts .jsx .tsx .vue .svelte .py .php .rb .go .rs .java .cs .swift .kt .sh
    .html .htm .css .scss .liquid .xml .yml .yaml .toml .ini .conf .cfg .env .sql .eml .rtf .bak .lock""".split())
# A folder named after passwords often has one in each file name, so those names are all hidden.
FOLDER_PASSWORD = re.compile(r"(?i)^(?:.*[\W_])?(?:" + NAME_WORDS + r")s?(?:[\W_].*)?$")
NAME_RANDOM = re.compile(r"(?=[\w+=-]*\d)(?=[\w+=-]*[a-z])(?=[\w+=-]*[A-Z])[\w+=-]{20,}|[0-9a-fA-F]{32,}")


# ---------- Finding secrets in text ----------

def looks_random(value):
    """Is this value likely to be a real password, and not a word, a path or code?"""
    if CODE_VALUE.match(value) or value.endswith("()") or re.fullmatch(r"[\d.:/-]+", value):
        return False
    has_letter = re.search(r"[^\W\d_]", value)
    return bool(has_letter and (re.search(r"\d", value) or re.search(r"[!@#$%^&*?~+]", value)))


def jwt_label(match):
    """A login token. Says more when it is a key that skips a database's rules."""
    part = match.group(1)
    try:
        role = json.loads(base64.urlsafe_b64decode(part + "=" * (-len(part) % 4))).get("role")
    except (ValueError, AttributeError, RecursionError):
        role = None
    if role == "service_role":
        return "likely", "Supabase service_role key. It skips every database rule"
    if role == "anon":
        return None
    return "maybe", "Login token"


def find_in_text(text, is_note=False):
    """Yield (group, line, what) for each place that looks like a secret. Never the secret itself."""
    newlines = [m.start() for m in re.finditer("\n", text)]
    seen, known_at = set(), []

    def result(group, position, what):
        item = (group, bisect.bisect_left(newlines, position) + 1, what)
        if item not in seen:
            seen.add(item)
            return [item]
        return []

    for label, pattern in KNOWN:
        for m in pattern.finditer(text):
            known_at.append(m.span())
            group = "example" if EXAMPLE.search(m.group()) else "maybe" if label in MAYBE_ONLY else "likely"
            yield from result(group, m.start(), MAYBE_ONLY.get(label, label))
    for m in JWT.finditer(text):
        known_at.append(m.span())
        found = jwt_label(m)
        if found:
            yield from result(found[0], m.start(), found[1])
    known_at.sort()
    starts = [start for start, _ in known_at]
    for pattern, what in NAMED:
        for m in pattern.finditer(text):
            start, value = m.start(1), m.group(1)
            before = bisect.bisect_right(starts, start) - 1
            inside_known = before >= 0 and known_at[before][1] > start
            if not inside_known and looks_random(value):
                yield from result("example" if EXAMPLE.search(value) else "maybe", start, what)
    for m in PLAIN_WORD.finditer(text) if is_note else ():
        if m.group(1).lower() not in NOT_A_PASSWORD:
            yield from result("maybe", m.start(1), WRITTEN_DOWN)


def password_column(text):
    """Does this table have a password column with something in it? Password managers export these."""
    lines = text.splitlines()
    if lines and re.fullmatch(r"(?i)\"?sep=.\"?", lines[0].strip()):  # some spreadsheets add this line first
        lines = lines[1:]
    delimiter = max(",;\t", key=lines[0].count) if lines else ","
    rows, columns = csv.reader(lines, delimiter=delimiter), []
    try:
        columns = [i for i, name in enumerate(next(rows, [])) if PASSWORD_COLUMN.match(name.strip())]
        return bool(columns) and any(i < len(row) and row[i].strip() for row in rows for i in columns)
    except csv.Error:
        return bool(columns)


# ---------- Reading the folder ----------

def is_link(info):
    """A symbolic link, or a Windows junction. Neither is ever followed."""
    return stat.S_ISLNK(info.st_mode) or getattr(info, "st_reparse_tag", 0) in (0xA0000003, 0xA000000C)


def is_online_only(info):
    """A cloud file that isn't on this computer. Opening it would download it."""
    mac = getattr(info, "st_flags", 0) & 0x40000000          # SF_DATALESS
    windows = getattr(info, "st_file_attributes", 0) & 0x441000  # OFFLINE, RECALL_ON_OPEN, RECALL_ON_DATA_ACCESS
    return bool(mac or windows)


def read_bytes(path):
    """Read an ordinary file without following a link that was swapped in a moment ago."""
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_BINARY", 0)
    with open(os.open(path, flags), "rb") as file:
        if not stat.S_ISREG(os.fstat(file.fileno()).st_mode):
            raise OSError
        return file.read(MAX_BYTES + 1)


def decode(data):
    """Bytes to text, or None if it isn't text."""
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return data.decode("utf-16", errors="replace").replace("\r\n", "\n").replace("\r", "\n")
    if b"\0" in data:
        return None
    return data.decode("utf-8-sig", errors="replace").replace("\r\n", "\n").replace("\r", "\n")


def walk(root, skipped, names_seen):
    """Yield (path, parts, size) for each ordinary file. Parts are the names below the chosen folder."""
    folders = [(root, ())]
    while folders:
        folder, parts = folders.pop()
        try:
            with os.scandir(folder) as entries:
                names = sorted(entry.name for entry in entries)
        except OSError:
            skipped.append(("folder could not be opened", parts))
            continue
        for name in names:
            path, here = os.path.join(folder, name), parts + (name,)
            names_seen.append(here)
            try:
                info = os.lstat(path)
            except OSError:
                skipped.append(("could not be opened", here))
                continue
            if is_online_only(info):
                skipped.append(("cloud file that isn't on this computer", here))
            elif is_link(info):
                skipped.append(("link, never followed", here))
            elif stat.S_ISDIR(info.st_mode):
                if name == ".git":
                    skipped.append(("saved history of old versions", here))
                    config = os.path.join(path, "config")  # it can hold a password in an address
                    if os.path.isfile(config) and not os.path.islink(config):
                        yield config, here + ("config",), os.path.getsize(config)
                elif name in SKIP_DIRS:
                    skipped.append((SKIP_DIRS[name], here))
                else:
                    folders.append((path, here))
            elif stat.S_ISREG(info.st_mode):
                yield path, here, info.st_size
            else:
                skipped.append(("not an ordinary file", here))


def scan(root):
    """Returns (number of files read, findings, skipped). File names are parts, not yet safe to print."""
    count, findings, skipped, names_seen = 0, [], [], []
    for path, parts, size in walk(root, skipped, names_seen):
        ext = os.path.splitext(parts[-1])[1].lower()
        if ext in VAULTS:
            findings.append(Finding("likely", parts, 0, f"{VAULTS[ext]}. Can't look inside"))
            continue
        if ext in UNREADABLE and ext != ".key":
            skipped.append((UNREADABLE[ext], parts))
            continue
        if size > MAX_BYTES:
            skipped.append(("over 5 MB", parts))
            continue
        try:
            data = read_bytes(path)
        except OSError:
            skipped.append(("could not be opened", parts))
            continue
        text = decode(data) if len(data) <= MAX_BYTES else None
        if text is None:  # a .key file can be a presentation or a private key
            skipped.append((UNREADABLE.get(ext, "not a text file"), parts))
            continue
        count += 1
        findings += [Finding(group, parts, line, what) for group, line, what in find_in_text(text, ext in NOTE_TYPES)]
        if ext in (".csv", ".tsv") and password_column(text):
            findings.append(Finding("likely", parts, 1, "Table with a password column. It may be a password manager export"))
    findings += [Finding("maybe", parts, 0, "The name of this file or folder may hold a secret. Open the folder it's in to see it")
                 for parts in names_seen if check_name(parts[-1])[1]]
    return count, findings, skipped


# ---------- Safe printing ----------

def unusual_words(text):
    """How many words in a name aren't ordinary ones. Splits "resetPassword" too."""
    return sum(word.lower() not in ORDINARY for word in re.findall(r"[A-Z]?[^\W\d_A-Z]+|[A-Z]+|\d+", text))


def check_name(name):
    """Returns (hide it, report it) for one file or folder name."""
    name = unicodedata.normalize("NFC", name)  # a Mac can save "ñ" as two characters
    stem, ext = os.path.splitext(name)
    if ext.lower() not in TEXT_TYPES | set(UNREADABLE) | set(VAULTS):
        stem = name  # what follows the dot may be part of a password
    if any(pattern.search(name) for _, pattern in KNOWN) or NAME_KEY.search(stem):
        return True, True
    stem = re.sub(r" \(\d{1,2}\)$", "", stem)  # a second download, such as "passwords (1)"
    word = NAME_PASSWORD.search(stem)
    if word and LIKE_A_PASSWORD.search(stem, word.end()):
        return True, True
    after_login = re.split(r"(?i)(?<![a-z])logins?(?![a-z])", stem, maxsplit=1)[1:]
    hide = word and unusual_words(NAME_PASSWORD.sub(" ", stem)) or after_login and unusual_words(after_login[0]) >= 2
    return bool(hide or NAME_RANDOM.search(name)), False


def safe_name(parts):
    """A path to print. A name that looks like it holds a secret is replaced, not shortened. It can't catch every one."""
    clean, private = [], False
    for part in parts:
        hide = private or check_name(part)[0]
        clean.append("[name hidden, it may hold a secret]" if hide else part)
        private = private or bool(FOLDER_PASSWORD.match(unicodedata.normalize("NFC", part)))
    return "".join(c if c.isprintable() else "?" for c in "/".join(clean)) or "the folder itself"


def report(count, findings, skipped, show_all=False):
    print(f"Read {count} file{'' if count == 1 else 's'}. Nothing was changed or sent anywhere.")
    for group, title in GROUPS.items():
        items = sorted((f for f in findings if f.group == group), key=lambda f: (f.file, f.line, f.what))
        if items:
            print(f"\n{title} ({len(items)})")
            for f in items:
                print(f"  {safe_name(f.file)}{':' + str(f.line) if f.line else ''}\n      {f.what}")
    if skipped:
        print(f"\nNOT READ ({len(skipped)})")
        for reason in sorted({reason for reason, _ in skipped}):
            names = sorted(safe_name(parts) for r, parts in skipped if r == reason)
            shown = names if show_all else names[:SHOW_SKIPPED]
            more = f", and {len(names) - len(shown)} more (add --all to list them)" if len(names) > len(shown) else ""
            print(f"  {reason} ({len(names)}): {', '.join(shown)}{more}")
    if findings:
        print("\nA match means look at this. Open the file yourself. If the secret is real, replace it, then delete this copy.")
    else:
        print("\nNothing found in the files I could read. That is NOT an all-clear.")
    print("This scanner can't read Word, PDF, spreadsheets, images, compressed files or locked password manager files.")
    print("It also misses secrets written in ways it doesn't know, and everything outside this folder.")


def refuse(message):
    print(message, file=sys.stderr)
    return 2


class QuietParser(argparse.ArgumentParser):
    """Never repeats what was typed, in case someone typed a secret."""

    def error(self, message):
        self.exit(2, "Give one folder: python3 scan.py path/to/folder\n")


def check_folder(folder):
    """Returns a reason not to scan this folder, or None."""
    plain = folder.rstrip("/\\") or folder
    if os.path.islink(plain):
        return "That is a link to another folder. Give the real folder instead."
    if not os.path.isdir(folder):
        return "That folder doesn't exist, or it isn't a folder."
    home = os.path.realpath(os.path.expanduser("~"))
    for above in (home, MAC_DATA + home):  # a Mac shows the same home folder in two places
        while True:  # the home folder itself, then each folder above it
            if os.path.exists(above) and os.path.samefile(folder, above):
                return "That is your whole home folder or more. Choose one smaller folder, such as one project."
            if os.path.dirname(above) == above:
                break
            above = os.path.dirname(above)
    return None


def main(argv=None):
    parser = QuietParser(description="Look for passwords and keys in one folder you choose. Read-only and offline.", allow_abbrev=False)
    parser.add_argument("folder", help="the folder to look in")
    parser.add_argument("--all", action="store_true", help="list every file that was not read")
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):  # some screens can't show every letter in a file name
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    try:
        problem = check_folder(args.folder)
        if problem:
            return refuse(problem)
        count, findings, skipped = scan(args.folder)
        report(count, findings, skipped, args.all)
    except KeyboardInterrupt:
        return refuse("Stopped early. The result is not complete.")
    except Exception:  # an error message could repeat a file's text, so it isn't shown
        return refuse("Something went wrong, so the result is not complete. No details are shown, in case they hold a secret.")
    if findings:
        return 1
    return 0 if count else refuse("No readable files in that folder, so nothing was checked.")


if __name__ == "__main__":
    sys.exit(main())
