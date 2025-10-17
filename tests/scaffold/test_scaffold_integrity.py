import re
import pytest
from difflib import SequenceMatcher, unified_diff
from pathlib import Path

TODO_PATTERN = re.compile(r"### TODO:.*")  # Matches TODO lines
SCAFFOLD_DIR = Path("original_scaffolds")
ROOT_DIR = Path(".")

def extract_regions(lines):
    allowed_blocks = []
    forbidden_blocks = []
    todo_comments = []
    malformed_todos = []

    inside_todo = False
    current_allowed = []

    for lineno, line in enumerate(lines):
        stripped = line.rstrip()
        if "### TODO" in stripped:
            todo_comments.append((lineno, stripped))

            if "BEGIN" in stripped:
                if inside_todo:
                    malformed_todos.append((lineno, stripped))  # nested BEGIN not allowed
                inside_todo = True
                current_allowed = []
                continue
            elif "END" in stripped:
                if not inside_todo:
                    malformed_todos.append((lineno, stripped))  # END without BEGIN
                inside_todo = False
                allowed_blocks.append("\n".join(current_allowed))
                continue
            else:
                # Marker exists but without BEGIN/END
                malformed_todos.append((lineno, stripped))
                continue

        if inside_todo:
            current_allowed.append(stripped)
        else:
            forbidden_blocks.append((lineno, stripped))

    return allowed_blocks, forbidden_blocks, todo_comments, malformed_todos

def normalize_line(line):
    return line.strip()

# 🔑 Collect all (scaffold, student) pairs automatically
def collect_pairs():
    pairs = []
    for scaffold_file in SCAFFOLD_DIR.glob("*.py"):
        student_file = ROOT_DIR / scaffold_file.name
        pairs.append((scaffold_file, student_file))
    return pairs

@pytest.mark.parametrize(
    "reference_file, student_file",
    collect_pairs(),
    ids=lambda p: str(p),
)
def test_scaffold_integrity(reference_file, student_file, caplog):
    caplog.set_level("INFO")

    reference_file = Path(reference_file)
    student_file = Path(student_file)

    if not student_file.exists():
        pytest.fail(f"Student file missing: expected {student_file}")

    # Read files
    with reference_file.open() as f:
        ref_lines = f.readlines()
    with student_file.open() as f:
        stud_lines = f.readlines()

    # Extract regions
    ref_allowed, ref_forbidden, ref_todos, _ = extract_regions(ref_lines)
    stud_allowed, stud_forbidden, stud_todos, malformed_todos = extract_regions(stud_lines)

    # Malformed TODO check
    if malformed_todos:
        for lineno, line in malformed_todos:
            print(f"[ERROR] Malformed TODO comment at line {lineno+1}: `{line}`")
        pytest.fail(f"Malformed TODO comments in {student_file}")

    # Forbidden region check
    ref_forb_lines = [normalize_line(line) for _, line in ref_forbidden if normalize_line(line)]
    stud_forb_lines = [normalize_line(line) for _, line in stud_forbidden if normalize_line(line)]

    sm = SequenceMatcher(None, ref_forb_lines, stud_forb_lines)
    diffs = []

    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "replace":
            for r_idx, s_idx in zip(range(i1, i2), range(j1, j2)):
                diffs.append(
                    f"Line {r_idx+1} changed: expected `{ref_forb_lines[r_idx]}`, "
                    f"found `{stud_forb_lines[s_idx]}`"
                )
        elif tag == "delete":
            for r_idx in range(i1, i2):
                diffs.append(f"Line {r_idx+1} missing: expected `{ref_forb_lines[r_idx]}`")
        elif tag == "insert":
            for s_idx in range(j1, j2):
                diffs.append(f"Extra line at student code {s_idx+1}: `{stud_forb_lines[s_idx]}`")

    if diffs:
        for d in diffs:
            print("[ERROR]", d)
        pytest.fail(f"Code outside allowed TODO blocks has been modified in {student_file}!")

    # TODO comments unchanged check
    ref_todo_lines = [normalize_line(c) for _, c in ref_todos if normalize_line(c)]
    stud_todo_lines = [normalize_line(c) for _, c in stud_todos if normalize_line(c)]
    if ref_todo_lines != stud_todo_lines:
        diff = "\n".join(
            unified_diff(
                ref_todo_lines, stud_todo_lines,
                lineterm="", fromfile="scaffold", tofile="student"
            )
        )
        print("[ERROR] TODO comments changed or removed:\n", diff)
        pytest.fail(f"TODO comments have been altered in {student_file}!")

    print(f"[INFO] Scaffold integrity check passed for {student_file}")
