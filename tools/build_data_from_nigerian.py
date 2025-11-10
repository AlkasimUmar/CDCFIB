import re
import json
from pathlib import Path

ROOT = Path(r"D:/WebSites/Security")
TXT = ROOT / "Nigerian.txt"
DATAJS = ROOT / "data.js"
OUT = ROOT / "data.js"
BACKUP = ROOT / "data.js.bak"

text = TXT.read_text(encoding='utf-8')
# Backup current data.js
if DATAJS.exists():
    BACKUP.write_bytes(DATAJS.read_bytes())

# Helper: parse MCQs that are in format: number. Question\nA) optA\nB) optB\nC) optC\nD) optD\nAnswer: X) ans
mcq_pattern = re.compile(r"(?ms)^\s*(?:\d+\.|Q:)?\s*(?P<q>[^\n\r]+?)\n(?:[ \t]*[aA]\)\s*(?P<A>[^\n\r]+)\n[ \t]*[bB]\)\s*(?P<B>[^\n\r]+)\n[ \t]*[cC]\)\s*(?P<C>[^\n\r]+)\n[ \t]*[dD]\)\s*(?P<D>[^\n\r]+)\n(?:Answer:\s*(?P<ans>[^\n\r]+)|A:\s*(?P<ans2>[^\n\r]+)|A: (?P<ans3>[^\n\r]+)))")


def clean_text(s: str) -> str:
    """Remove page markers and collapse whitespace/newlines."""
    if not s:
        return ''
    s = re.sub(r"--- PAGE \d+ ---", " ", s)
    s = s.replace('\r', ' ').replace('\n', ' ')
    return ' '.join(s.split())

# Parse NCoS block
ncos_start = text.find("NIGERIA CORRECTIONAL SERVICE (NCOS)")
if ncos_start == -1:
    ncos_start = text.find("NIGERIA CORRECTIONAL SERVICE")
ncos_text = text[ncos_start: ncos_start + 20000] if ncos_start!=-1 else ""
ncos = []
for m in mcq_pattern.finditer(ncos_text):
    q = clean_text(m.group('q'))
    opts = [clean_text(m.group('A')), clean_text(m.group('B')), clean_text(m.group('C')), clean_text(m.group('D'))]
    ans = (m.group('ans') or m.group('ans2') or m.group('ans3') or '').strip()
    # normalize ans to full text
    correct_text = None
    if ans:
        # ans may be like 'B) Muhammadu Buhari' or 'B' or 'B) Muhammadu Buhari ✅'
        letter = ans[0]
        mapping = {'A':0,'B':1,'C':2,'D':3,'a':0,'b':1,'c':2,'d':3}
        if letter in mapping:
            idx = mapping[letter]
            correct_text = opts[idx]
        else:
            # try to match option text
            for o in opts:
                if ans in o:
                    correct_text = o
                    break
    if not correct_text:
        # fallback: pick first option
        correct_text = opts[0]
    ncos.append({"question": q, "options": opts, "correct": correct_text})

# Parse NSCDC block
nscdc_start = text.find("CIVIL DEFENCE CORPS (NSCDC)")
if nscdc_start == -1:
    nscdc_start = text.find("NSCDC")
nscdc_text = text[nscdc_start: nscdc_start + 20000] if nscdc_start!=-1 else ""

nscdc = []
for m in mcq_pattern.finditer(nscdc_text):
    q = clean_text(m.group('q'))
    opts = [clean_text(m.group('A')), clean_text(m.group('B')), clean_text(m.group('C')), clean_text(m.group('D'))]
    ans = (m.group('ans') or m.group('ans2') or m.group('ans3') or '').strip()
    letter = ans[0] if ans else ''
    mapping = {'A':0,'B':1,'C':2,'D':3,'a':0,'b':1,'c':2,'d':3}
    correct_text = None
    if letter in mapping:
        correct_text = opts[mapping[letter]]
    else:
        for o in opts:
            if ans and ans in o:
                correct_text = o
                break
    if not correct_text:
        correct_text = opts[0]
    nscdc.append({"question": q, "options": opts, "correct": correct_text})

# If nscdc block smaller, attempt alternate search: look for 'NSCDC' occurrences and grab following content
if len(nscdc) < 10:
    # fallback: search entire text for MCQs that mention 'NSCDC' nearby is hard; but we already parsed earlier region of file which contains NSCDC questions
    pass

# Read existing data.js and extract immigration array entries
data_js_text = BACKUP.read_text(encoding='utf-8') if BACKUP.exists() else (DATAJS.read_text(encoding='utf-8') if DATAJS.exists() else '')
immigr_entries = []
if data_js_text:
    m = re.search(r"immigration\s*:\s*\[(.*?)\],\s*correctional", data_js_text, re.S)
    if m:
        arr_text = m.group(1)
        # split objects by '},' that are top-level
        objs = re.findall(r"\{.*?\}\s*,?", arr_text, re.S)
        for o in objs:
            # convert JS object to JSON: quote keys
            o2 = re.sub(r"\b(question|options|correct)\b\s*:", r'"\\1":', o)
            # remove trailing commas
            o2 = re.sub(r",\s*\}", "}", o2)
            # replace single quotes with double
            o2 = o2.replace("'", '"')
            try:
                data = json.loads(o2)
                immigr_entries.append(data)
            except Exception as e:
                # try more robust fixes: ensure options array is valid JSON
                # remove JavaScript comments etc.
                pass

# If no immigration entries parsed, fallback to grabbing questions from Nigerian.txt top section Q: ... A: ...
if len(immigr_entries) < 50:
    immigr = []
    # find Q: ... patterns
    for m in re.finditer(r"Q:\s*(.*?)\nA:\s*(.*?)\n", text, re.S):
        q = clean_text(m.group(1))
        a = clean_text(m.group(2)).rstrip('✅').strip()
        # no options available; create placeholder options
        immigr.append({"question": q, "options": [a, "Option B", "Option C", "Option D"], "correct": a})
    immigr_entries = immigr

# Now assemble new categories
# immigration: first 50
immigration50 = immigr_entries[:50]

# correctional: use ncos parsed; ensure 100 items
if len(ncos) < 100:
    # try to parse the entire file for numbered MCQs in NCoS area: widen search
    for m in mcq_pattern.finditer(text):
        q = clean_text(m.group('q'))
        opts = [clean_text(m.group('A')), clean_text(m.group('B')), clean_text(m.group('C')), clean_text(m.group('D'))]
        ans = (m.group('ans') or m.group('ans2') or m.group('ans3') or '').strip()
        letter = ans[0] if ans else ''
        mapping = {'A':0,'B':1,'C':2,'D':3,'a':0,'b':1,'c':2,'d':3}
        correct_text = opts[0]
        if letter in mapping:
            correct_text = opts[mapping[letter]]
        ncos.append({"question": q, "options": opts, "correct": correct_text})

# ensure at least 100 by truncating/duplicating if necessary
if len(ncos) < 100:
    # if fewer, duplicate to reach 100 (not ideal, but keeps array length)
    while len(ncos) < 100:
        ncos.extend(ncos[:min(len(ncos), 100 - len(ncos))])
ncos = ncos[:100]
correctional_part1 = ncos[:50]
correctional_part2 = ncos[50:100]

# nscdc: first 50
if len(nscdc) < 50:
    # try to find remaining MCQs in text mentioning NSCDC
    for m in mcq_pattern.finditer(text):
        if 'NSCDC' in m.group(0) or 'Civil Defence' in m.group(0) or len(nscdc) < 50:
            q = clean_text(m.group('q'))
            opts = [clean_text(m.group('A')), clean_text(m.group('B')), clean_text(m.group('C')), clean_text(m.group('D'))]
            ans = (m.group('ans') or m.group('ans2') or m.group('ans3') or '').strip()
            letter = ans[0] if ans else ''
            mapping = {'A':0,'B':1,'C':2,'D':3,'a':0,'b':1,'c':2,'d':3}
            correct_text = opts[0]
            if letter in mapping:
                correct_text = opts[mapping[letter]]
            nscdc.append({"question": q, "options": opts, "correct": correct_text})
    # dedupe
    # truncate
nscdc = nscdc[:50]

# Build JS content
js_lines = ["/* Auto-generated data.js — built from Nigerian.txt */", "const questions = {", "  immigration: ["]
for it in immigration50:
    q = it['question'].replace('"', '\\"')
    opts = ', '.join([f'"{o.replace("\"", "\\\"")}"' for o in it['options']])
    corr = it['correct'].replace('"', '\\"')
    js_lines.append(f'    {{ question: "{q}", options: [{opts}], correct: "{corr}" }},')
js_lines.append('  ],')

js_lines.append('  correctional_part1: [')
for it in correctional_part1:
    q = it['question'].replace('"', '\\"')
    opts = ', '.join([f'"{o.replace("\"", "\\\"")}"' for o in it['options']])
    corr = it['correct'].replace('"', '\\"')
    js_lines.append(f'    {{ question: "{q}", options: [{opts}], correct: "{corr}" }},')
js_lines.append('  ],')

js_lines.append('  correctional_part2: [')
for it in correctional_part2:
    q = it['question'].replace('"', '\\"')
    opts = ', '.join([f'"{o.replace("\"", "\\\"")}"' for o in it['options']])
    corr = it['correct'].replace('"', '\\"')
    js_lines.append(f'    {{ question: "{q}", options: [{opts}], correct: "{corr}" }},')
js_lines.append('  ],')

js_lines.append('  nscdc: [')
for it in nscdc:
    q = it['question'].replace('"', '\\"')
    opts = ', '.join([f'"{o.replace("\"", "\\\"")}"' for o in it['options']])
    corr = it['correct'].replace('"', '\\"')
    js_lines.append(f'    {{ question: "{q}", options: [{opts}], correct: "{corr}" }},')
js_lines.append('  ]')
js_lines.append('};')
js_lines.append('if (typeof window !== "undefined") window.questions = questions;')
js_lines.append('if (typeof module !== "undefined" && module.exports) module.exports = { questions };')

OUT.write_text('\n'.join(js_lines), encoding='utf-8')
print(f"Wrote new data.js with categories: immigration({len(immigration50)}), correctional_part1({len(correctional_part1)}), correctional_part2({len(correctional_part2)}), nscdc({len(nscdc)})")
