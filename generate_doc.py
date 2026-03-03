from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = Document()

style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)

# --- Title ---
title = doc.add_heading('Valg Demo Codebase: Violations Walkthrough', level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    'This document provides a detailed walkthrough of the violations injected into the '
    'valg-test-project demo codebase, including the exact file locations, line numbers, '
    'explanations of why each violates its respective MOP property, conforming counterparts '
    'in the same codebase, and instructions on how to introduce additional violations.'
)

# ============================================================
# VIOLATION 1
# ============================================================
doc.add_heading('Violation 1: Collection_UnsafeIterator (line 64)', level=1)

doc.add_heading('Violating code — CollectionUtils.java:61-73', level=2)
code1 = doc.add_paragraph()
code1.style = doc.styles['Normal']
run = code1.add_run(
    'public static List<Integer> unsafeRemoveEven(List<Integer> numbers) {\n'
    '    List<Integer> list = new ArrayList<>(numbers);\n'
    '    try {\n'
    '        for (Integer n : list) {        // line 64: for-each creates an iterator internally\n'
    '            if (n % 2 == 0) {\n'
    '                list.remove(n);          // line 66: modifying the list while iterator is active\n'
    '            }\n'
    '        }\n'
    '    } catch (ConcurrentModificationException e) {\n'
    '        // Expected — caught for demonstration\n'
    '    }\n'
    '    return list;\n'
    '}'
)
run.font.name = 'Courier New'
run.font.size = Pt(9)

doc.add_heading('Why it violates', level=2)
doc.add_paragraph(
    'The for-each loop creates a hidden Iterator. Calling list.remove() modifies the '
    'collection directly, invalidating that iterator. Java throws ConcurrentModificationException.'
)

doc.add_heading('Conforming counterpart — CollectionUtils.java:15-25 (filterOut)', level=2)
code1c = doc.add_paragraph()
run = code1c.add_run(
    'Iterator<T> it = result.iterator();\n'
    'while (it.hasNext()) {\n'
    '    T item = it.next();\n'
    '    if (item.equals(valueToRemove)) {\n'
    '        it.remove();             // line 21: uses iterator.remove() — SAFE\n'
    '    }\n'
    '}'
)
run.font.name = 'Courier New'
run.font.size = Pt(9)

doc.add_heading('How to break it', level=2)
doc.add_paragraph(
    'Change line 21 from it.remove() to result.remove(item). This switches from the safe '
    'iterator-based removal to direct collection modification during iteration, which will '
    'trigger the Collection_UnsafeIterator violation.'
)

# ============================================================
# VIOLATION 2
# ============================================================
doc.add_heading('Violation 2: Iterator_HasNext (line 115)', level=1)

doc.add_heading('Violating code — CollectionUtils.java:113-116', level=2)
code2 = doc.add_paragraph()
run = code2.add_run(
    'public static <T> T getFirst(List<T> list) {\n'
    '    Iterator<T> it = list.iterator();\n'
    '    return it.next();            // line 115: no hasNext() check before next()\n'
    '}'
)
run.font.name = 'Courier New'
run.font.size = Pt(9)

doc.add_heading('Why it violates', level=2)
doc.add_paragraph(
    'Calling next() without first calling hasNext() can throw NoSuchElementException on empty '
    'lists. The MOP property requires hasNext() before every next().'
)

doc.add_heading('Conforming counterpart 1 — CollectionUtils.java:17-19 (filterOut)', level=2)
code2c1 = doc.add_paragraph()
run = code2c1.add_run(
    'Iterator<T> it = result.iterator();\n'
    'while (it.hasNext()) {       // line 18: hasNext() checked\n'
    '    T item = it.next();      // line 19: safe\n'
    '}'
)
run.font.name = 'Courier New'
run.font.size = Pt(9)

doc.add_heading('Conforming counterpart 2 — CollectionUtilsTest.java:137-140 (testIteratorPattern)', level=2)
code2c2 = doc.add_paragraph()
run = code2c2.add_run(
    'Iterator<String> it = items.iterator();\n'
    'while (it.hasNext()) {       // line 139: hasNext() checked\n'
    '    sb.append(it.next())     // line 140: safe\n'
    '}'
)
run.font.name = 'Courier New'
run.font.size = Pt(9)

doc.add_heading('Conforming counterpart 3 — CollectionUtils.java:80-82 (removeNullValues)', level=2)
code2c3 = doc.add_paragraph()
run = code2c3.add_run(
    'Iterator<String> keyIter = map.keySet().iterator();\n'
    'while (keyIter.hasNext()) {  // line 81: hasNext() checked\n'
    '    String key = keyIter.next(); // line 82: safe\n'
    '}'
)
run.font.name = 'Courier New'
run.font.size = Pt(9)

doc.add_heading('How to break any of them', level=2)
doc.add_paragraph(
    'Remove the while (it.hasNext()) wrapper and call it.next() directly. For example, '
    'in filterOut, replace the while loop with a direct it.next() call without the hasNext() guard.'
)

# ============================================================
# VIOLATION 3
# ============================================================
doc.add_heading('Violation 3: Collections_SynchronizedCollection (line 124)', level=1)

doc.add_heading('Violating code — CollectionUtils.java:122-128', level=2)
code3 = doc.add_paragraph()
run = code3.add_run(
    'public static String joinSyncList(List<String> syncList) {\n'
    '    StringBuilder sb = new StringBuilder();\n'
    '    for (String s : syncList) {  // line 124: iterating WITHOUT synchronized(syncList) block\n'
    '        sb.append(s).append(",");\n'
    '    }\n'
    '    return sb.toString();\n'
    '}'
)
run.font.name = 'Courier New'
run.font.size = Pt(9)

doc.add_heading('Why it violates', level=2)
doc.add_paragraph(
    'Collections.synchronizedList() returns a list where individual operations are thread-safe, '
    'but iteration is not. The Javadoc explicitly says you must wrap iteration in '
    'synchronized(list) { ... }. Without it, another thread could modify the list mid-iteration.'
)

doc.add_heading('Conforming fix would be', level=2)
code3fix = doc.add_paragraph()
run = code3fix.add_run(
    'synchronized (syncList) {\n'
    '    for (String s : syncList) { ... }\n'
    '}'
)
run.font.name = 'Courier New'
run.font.size = Pt(9)

doc.add_heading('Where the synchronized list is created — CollectionUtils.java:93-98 (createSyncList)', level=2)
code3c = doc.add_paragraph()
run = code3c.add_run(
    'List<String> syncList = Collections.synchronizedList(new ArrayList<>());\n'
    'for (String item : items) {\n'
    '    syncList.add(item);          // line 96: individual add() is safe (auto-synchronized)\n'
    '}'
)
run.font.name = 'Courier New'
run.font.size = Pt(9)

doc.add_paragraph(
    'This doesn\'t violate because add() is a single synchronized operation, not iteration.'
)

doc.add_heading('Where else you could break it', level=2)
doc.add_paragraph(
    'CollectionUtilsTest.java:111-114 (testCreateSyncList): If you added a for-each loop over '
    'the result here without a synchronized block, it would also trigger the violation.'
)

# ============================================================
# VIOLATION 4
# ============================================================
doc.add_heading('Violation 4: CharSequence_NotInMap (line 138)', level=1)

doc.add_heading('Violating code — CollectionUtils.java:134-141', level=2)
code4 = doc.add_paragraph()
run = code4.add_run(
    'Map<CharSequence, Integer> map = new HashMap<>();\n'
    'StringBuilder key1 = new StringBuilder("hello");\n'
    'StringBuilder key2 = new StringBuilder("world");\n'
    'map.put(key1, 1);               // line 138: StringBuilder as HashMap key\n'
    'map.put(key2, 2);               // line 139: same problem'
)
run.font.name = 'Courier New'
run.font.size = Pt(9)

doc.add_heading('Why it violates', level=2)
doc.add_paragraph(
    'StringBuilder implements CharSequence but does not override hashCode() or equals(). '
    'It inherits Object.hashCode() which is identity-based. So '
    'new StringBuilder("hello").equals(new StringBuilder("hello")) is false. Using it as a '
    'map key means you can never look up the value again with an equivalent key.'
)

doc.add_heading('Conforming counterparts', level=2)
doc.add_paragraph(
    'Every other map usage in the codebase uses String keys, which properly implements '
    'hashCode()/equals():'
)

table4 = doc.add_table(rows=5, cols=3)
table4.style = 'Table Grid'
table4.alignment = WD_TABLE_ALIGNMENT.CENTER

hdr = table4.rows[0].cells
hdr[0].text = 'Location'
hdr[1].text = 'Code'
hdr[2].text = 'Status'
for cell in hdr:
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.bold = True

row1 = table4.rows[1].cells
row1[0].text = 'CollectionUtils.java:31'
row1[1].text = 'Map<T, Integer> counts = new HashMap<>()'
row1[2].text = 'Safe (tested with String)'

row2 = table4.rows[2].cells
row2[0].text = 'CollectionUtils.java:42'
row2[1].text = 'Map<String, Integer> result = new HashMap<>(a)'
row2[2].text = 'Safe (String keys)'

row3 = table4.rows[3].cells
row3[0].text = 'CollectionUtils.java:79'
row3[1].text = 'Map<String, String> map = new HashMap<>(input)'
row3[2].text = 'Safe (String keys)'

row4 = table4.rows[4].cells
row4[0].text = 'CollectionUtilsTest.java:148'
row4[1].text = 'Map<String, Integer> map = new HashMap<>()'
row4[2].text = 'Safe (String keys)'

doc.add_paragraph('')

doc.add_heading('How to break any of them', level=2)
doc.add_paragraph(
    'Change the key type from String to StringBuilder or StringBuffer (both are CharSequence '
    'without proper hashCode). For example, in countOccurrences at line 31, change '
    'Map<T, Integer> to Map<CharSequence, Integer> and pass StringBuilder instances.'
)

# ============================================================
# SUMMARY TABLE
# ============================================================
doc.add_heading('Summary Map', level=1)

summary = doc.add_table(rows=11, cols=4)
summary.style = 'Table Grid'
summary.alignment = WD_TABLE_ALIGNMENT.CENTER

hdr = summary.rows[0].cells
hdr[0].text = 'Line'
hdr[1].text = 'Status'
hdr[2].text = 'Property'
hdr[3].text = 'How to flip'
for cell in hdr:
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.bold = True

data = [
    ('21', 'Conforming', 'Collection_UnsafeIterator', 'Change it.remove() to result.remove(item)'),
    ('64', 'VIOLATING', 'Collection_UnsafeIterator', '—'),
    ('18-19', 'Conforming', 'Iterator_HasNext', 'Remove hasNext() check, call next() directly'),
    ('80-82', 'Conforming', 'Iterator_HasNext', 'Same — remove hasNext() guard'),
    ('115', 'VIOLATING', 'Iterator_HasNext', '—'),
    ('124', 'VIOLATING', 'Collections_SynchronizedCollection', '—'),
    ('96', 'Conforming', 'Collections_SynchronizedCollection', 'Add a for-each loop without synchronized block'),
    ('138', 'VIOLATING', 'CharSequence_NotInMap', '—'),
    ('31, 42, 79', 'Conforming', 'CharSequence_NotInMap', 'Change String key type to StringBuilder'),
    ('139-140 (test)', 'Conforming', 'Iterator_HasNext', 'Remove hasNext() check in testIteratorPattern'),
]

for i, (line, status, prop, how) in enumerate(data):
    row = summary.rows[i + 1].cells
    row[0].text = line
    row[1].text = status
    row[2].text = prop
    row[3].text = how
    if status == 'VIOLATING':
        for paragraph in row[1].paragraphs:
            for run in paragraph.runs:
                run.bold = True
                run.font.color.rgb = RGBColor(255, 0, 0)

output_path = '/Users/mainulhossain/Downloads/valg-test-project/Valg_Demo_Violations_Walkthrough.docx'
doc.save(output_path)
print(f'Document saved to: {output_path}')
