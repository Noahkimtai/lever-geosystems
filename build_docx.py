from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

INK = RGBColor(0x13, 0x21, 0x3A)
INK_SOFT = RGBColor(0x4A, 0x5A, 0x72)
ACCENT = RGBColor(0x7A, 0x4F, 0x24)
ACCENT_2 = RGBColor(0x3E, 0x6B, 0x54)
FAINT = RGBColor(0x79, 0x8A, 0x9F)
LINE = "C7CFC2"

doc = Document()

# base style
normal = doc.styles['Normal']
normal.font.name = 'Calibri'
normal.font.size = Pt(11)
normal.font.color.rgb = INK_SOFT
normal.paragraph_format.space_after = Pt(10)
normal.paragraph_format.line_spacing = 1.3

for section in doc.sections:
    section.left_margin = Cm(2.3)
    section.right_margin = Cm(2.3)
    section.top_margin = Cm(1.8)
    section.bottom_margin = Cm(1.8)

def set_cell_shading(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def set_cell_border_bottom(cell, color=LINE, sz=4):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement('w:tcBorders')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), str(sz))
    bottom.set(qn('w:color'), color)
    borders.append(bottom)
    tcPr.append(borders)

def eyebrow(text, color=ACCENT):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text.upper())
    run.font.size = Pt(9)
    run.font.bold = True
    run.font.color.rgb = color
    run.font.name = 'Consolas'
    return p

def h1(text):
    p = doc.add_heading(level=1)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(14)
    run = p.add_run(text)
    run.font.size = Pt(26)
    run.font.color.rgb = INK
    run.font.name = 'Calibri'
    run.font.bold = True
    return p

def h2(text):
    p = doc.add_heading(level=2)
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(10)
    run = p.add_run(text)
    run.font.size = Pt(18)
    run.font.color.rgb = INK
    run.font.name = 'Calibri'
    run.font.bold = True
    return p

def h3(text, color=ACCENT_2):
    p = doc.add_heading(level=3)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.font.size = Pt(13)
    run.font.color.rgb = color
    run.font.bold = True
    return p

def body(text, size=11, color=INK_SOFT, italic=False, bold=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.italic = italic
    run.bold = bold
    return p

def bullet(text, lead=None):
    p = doc.add_paragraph(style='List Bullet')
    if lead:
        r = p.add_run(lead + ' ')
        r.bold = True
        r.font.color.rgb = INK
        r2 = p.add_run(text)
        r2.font.color.rgb = INK_SOFT
    else:
        r = p.add_run(text)
        r.font.color.rgb = INK_SOFT
    return p

def hr():
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:color'), LINE)
    pBdr.append(bottom)
    pPr.append(pBdr)

def sheet_tag(num):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run('SHEET ' + num)
    run.font.size = Pt(9)
    run.font.name = 'Consolas'
    run.font.color.rgb = FAINT
    run.font.bold = True
    return p

# ---------------- COVER ----------------
eyebrow('Sheet 00 — Title & Control Data')
h1('LEVER GEOSYSTEMS')
p = doc.add_paragraph()
r = p.add_run('Where field data becomes decision infrastructure.')
r.italic = True
r.font.size = Pt(14)
r.font.color.rgb = ACCENT
p.paragraph_format.space_after = Pt(16)

# title block table
tb = doc.add_table(rows=4, cols=4)
tb.alignment = WD_TABLE_ALIGNMENT.LEFT
tb.autofit = True

def tb_cell(row, col, label, value, span=1):
    cell = tb.cell(row, col)
    if span > 1:
        cell = cell.merge(tb.cell(row, col + span - 1))
    cell.text = ''
    p1 = cell.paragraphs[0]
    p1.paragraph_format.space_after = Pt(1)
    r1 = p1.add_run(label.upper())
    r1.font.size = Pt(7.5)
    r1.font.name = 'Consolas'
    r1.font.color.rgb = FAINT
    p2 = cell.add_paragraph()
    r2 = p2.add_run(value)
    r2.font.size = Pt(10)
    r2.font.name = 'Consolas'
    r2.font.color.rgb = INK
    set_cell_shading(cell, 'FFFFFF')
    set_cell_border_bottom(cell)

tb_cell(0, 0, 'Document', 'Value Proposition & Capability Overview', span=2)
tb_cell(0, 2, 'Prepared For', 'General Distribution', span=2)
tb_cell(1, 0, 'Scale', 'N.T.S.')
tb_cell(1, 1, 'Date', '2026-12-26')
tb_cell(1, 2, 'Sheet', '00 of 09')
tb_cell(1, 3, 'Rev', 'A')
tb_cell(2, 0, 'Disciplines', 'Technology — Engineering — Geospatial', span=4)
# remove default table style borders, add outer border look via shading already; keep simple grid
tb.style = 'Table Grid'

doc.add_paragraph()
body('Lever Geosystems is a technology, engineering, and geospatial company. We run field and technical services — survey, mapping, civil and infrastructure engineering, GIS — and we build the software that those services run on. Every engagement produces a deliverable for the client and a reusable capability for the company. That is the entire thesis, and the rest of this document is the detail behind it.', size=11.5)

doc.add_page_break()

# ---------------- 01 EXEC SUMMARY ----------------
sheet_tag('01')
h2('Executive Summary')
body('A single accountable partner for organizations that need spatial and physical-world data turned into engineering decisions — staffed like a services firm, instrumented like a software company.', size=12.5, color=INK, bold=False)

body('Most organizations that need geospatial or engineering work done face a choice between two incomplete options: hire a services firm that delivers a report, a drawing set, or a point cloud and then disappears until the next contract; or buy software that promises automation but still requires in-house expertise to configure, clean, and interpret. Neither option closes the loop between collecting data about the physical world and acting on it with confidence.')

body("Lever Geosystems closes that loop by operating as both. We take on the survey crew, the design engineer, and the GIS analyst work directly — and we build the pipelines, field tools, and dashboards that make that work faster and more repeatable each time we do it. Clients get expert delivery today and a growing technical asset over time, rather than a one-off deliverable that ages the moment it's filed.")

q = doc.add_paragraph()
q.paragraph_format.left_indent = Cm(0.6)
qr = q.add_run('"The deliverable is the proof of work. The tool that produced it is the asset."')
qr.italic = True
qr.font.color.rgb = INK
qr.font.size = Pt(12)

hr()

# ---------------- 02 PROBLEM ----------------
sheet_tag('02')
h2('The Problem')
body('The industry is organized around a split that no longer matches how the work actually gets done.', color=INK, size=12)

bullet("Drone imagery, LiDAR scans, GNSS control points, and borehole logs are captured cleanly and then sit unprocessed for weeks, reformatted by hand between a field tablet, a desktop processing tool, and a drawing package.", lead="Field data stalls before it's useful.")
bullet("General-purpose GIS and survey platforms optimize for the broadest customer, not the specific workflow a given crew or design team runs every day — so every firm ends up with a shadow layer of spreadsheets and macros patching the gap.", lead="Software is built for a demo, not a job site.")
bullet("The people who understand what breaks in the field rarely write the tools meant to fix it, and the people writing the tools rarely carry instruments or stamp drawings — so improvement cycles are slow and secondhand.", lead="Service firms and software vendors don't talk to each other.")
bullet("Redundant data capture, delayed deliverables, and decisions made against stale maps or outdated models — all symptoms of a value chain with too many disconnected handoffs.", lead="The cost lands on the client.")

hr()

# ---------------- 03 MODEL ----------------
sheet_tag('03')
h2('The Model')
body('A services-and-technology flywheel, not two separate business lines.', color=INK, size=12)
body('Every Lever engagement is designed to run twice: once as billable delivery for the client, and once as an input to our own tooling. A survey workflow that gets automated on one project ships faster on the next. A QA checklist written for one engineering review becomes a standard applied across the portfolio. Over time, the tools absorb more of the repeatable work, which lowers delivery cost and turnaround — and that advantage is only available to a firm that does both the fieldwork and the software itself.')

flow_items = [
    ('01', 'Service engagement', 'Survey, design, mapping, or analysis work delivered for a paying client.'),
    ('02', 'Tooling extracted', 'Repeatable steps become scripts, templates, and pipeline components.'),
    ('03', 'Platform compounds', 'Tooling is hardened into the shared technology platform used firm-wide.'),
    ('04', 'Next engagement is faster', 'Lower delivery cost and shorter turnaround, reinvested into margin or price.'),
]
ft = doc.add_table(rows=1, cols=4)
ft.style = 'Table Grid'
for i, (n, title, desc) in enumerate(flow_items):
    cell = ft.cell(0, i)
    cell.text = ''
    p1 = cell.paragraphs[0]
    r1 = p1.add_run(n)
    r1.font.name = 'Consolas'
    r1.font.size = Pt(8)
    r1.font.color.rgb = ACCENT
    p2 = cell.add_paragraph()
    r2 = p2.add_run(title)
    r2.bold = True
    r2.font.size = Pt(10)
    r2.font.color.rgb = INK
    p3 = cell.add_paragraph()
    r3 = p3.add_run(desc)
    r3.font.size = Pt(9)
    r3.font.color.rgb = INK_SOFT
    set_cell_shading(cell, 'F3F5F1')

doc.add_paragraph()
mt = doc.add_table(rows=5, cols=3)
mt.style = 'Table Grid'
hdr = ['Dimension', 'Traditional split model', 'Lever model']
rows = [
    ('Accountability', 'Services firm and software vendor point at each other', 'One partner, one point of contact'),
    ('Improvement loop', 'Field feedback reaches tooling secondhand, if at all', 'Field crews and toolmakers are the same organization'),
    ('Data ownership', "Often locked into a vendor's proprietary format", 'Delivered in open, client-owned formats'),
    ('Cost trend over time', 'Flat — each project re-pays the same overhead', 'Declining — automation absorbs repeatable work'),
]
for c, text in enumerate(hdr):
    cell = mt.cell(0, c)
    cell.text = ''
    r = cell.paragraphs[0].add_run(text.upper())
    r.bold = True
    r.font.size = Pt(8.5)
    r.font.name = 'Consolas'
    r.font.color.rgb = FAINT
    set_cell_shading(cell, 'E3E8E0')
for ri, (a, b, c) in enumerate(rows, start=1):
    vals = [a, b, c]
    for ci, v in enumerate(vals):
        cell = mt.cell(ri, ci)
        cell.text = ''
        r = cell.paragraphs[0].add_run(v)
        r.font.size = Pt(9.5)
        r.font.color.rgb = INK if ci == 0 else (FAINT if ci == 1 else ACCENT_2)
        if ci == 0:
            r.bold = True

doc.add_page_break()

# ---------------- 04 SERVICE PILLARS ----------------
sheet_tag('04')
h2('Service Pillars')
body('Three disciplines, delivered by one team, informing one platform.', color=INK, size=12)

pillars = [
    ('Geospatial', ACCENT_2, 'The ground truth layer. Precise measurement and representation of land, assets, and terrain.',
     ['Cadastral, topographic & construction survey', 'GNSS and control network establishment', 'Drone, LiDAR & photogrammetric mapping', 'Remote sensing & change detection', 'GIS data management & spatial analysis']),
    ('Engineering', ACCENT, 'Judgment applied to the data. Design and technical oversight grounded in accurate spatial inputs.',
     ['Land development & site engineering', 'Infrastructure & utility design support', 'Technical due diligence & feasibility studies', 'QA/QC and as-built verification', 'Construction-phase technical support']),
    ('Technology', ACCENT_2, 'The leverage layer. Software, data, and AI work that make the other two pillars faster and more consistent.',
     ['Software engineering — field apps & client platforms', 'Data engineering — pipelines & systems integration', 'Data science & AI — classification, prediction, anomaly detection', 'GIS platforms & client-facing dashboards', 'Cloud infrastructure for spatial data']),
]
for name, color, desc, items in pillars:
    h3('PILLAR — ' + name.upper(), color=color)
    body(desc, size=10.5)
    for it in items:
        bullet(it)

body("The three pillars are staffed as one team by design — a tool built for a survey crew is shaped by someone who has stood in the field running it, and a design review is informed by analysts who understand how the underlying data was actually captured.", size=9.5, color=FAINT, italic=True)

hr()

# ---------------- 05 TECH PLATFORM ----------------
sheet_tag('05')
h2('Technology Platform')
body('Tools built from real engagements, not built in advance of them.', color=INK, size=12)
body('Our technology roadmap is shaped directly by what our own field and engineering teams need, then extended to clients once it’s proven on a live project. The platform is organized around six functions:')

functions = [
    ('Capture', 'Field data collection', 'Offline-first mobile tooling for survey crews and field engineers, built around the forms, codes, and checks a given workflow actually needs — not a generic data dictionary.'),
    ('Software Engineering', 'Platforms & applications', 'The field apps, client portals, and internal tools above are built and maintained in-house — so the roadmap follows what a crew or client actually needs next, not a vendor’s release cycle.'),
    ('Data Engineering', 'Pipelines & integration', 'Point-cloud registration, orthomosaic generation, and system-to-system integration run as repeatable, monitored pipelines instead of manual, tool-by-tool handoffs.'),
    ('Data Science & AI', 'Modeling & prediction', 'Classification of imagery and point clouds, anomaly detection in survey and sensor data, and predictive models for asset condition and land change — applied where it measurably sharpens a decision, not as a label.'),
    ('Visualize', 'Client-facing dashboards', 'A living view of a client’s own asset, site, or land data — so a deliverable is a dashboard a client can query, not only a PDF that ages the day it’s issued.'),
    ('Verify', 'Automated QA/QC', 'Rule-based and model-assisted checks against survey and engineering deliverables, catching the class of error that normally surfaces only after construction has started.'),
]
for tag, title, desc in functions:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(tag.upper())
    r.bold = True
    r.font.size = Pt(9)
    r.font.name = 'Consolas'
    r.font.color.rgb = ACCENT
    h = doc.add_paragraph()
    h.paragraph_format.space_after = Pt(2)
    rh = h.add_run(title)
    rh.bold = True
    rh.font.size = Pt(11.5)
    rh.font.color.rgb = INK
    body(desc, size=10)

body('Each function above is deployed first internally, on paid service work, then offered to clients directly as a standalone tool or embedded in a retained engagement — see Sheet 08.', size=9.5, color=FAINT, italic=True)

doc.add_page_break()

# ---------------- 06 MARKETS ----------------
sheet_tag('06')
h2('Markets Served')
body('Full-spectrum coverage across the sectors where spatial data drives physical decisions.', color=INK, size=12)

markets = [
    ('Land development & real estate', 'Cadastral survey, topographic mapping, site feasibility and layout support'),
    ('Infrastructure & public works', 'Control survey, utility mapping, as-built verification, design coordination'),
    ('Natural resources', 'Mining volumetrics, agricultural land assessment, forestry inventory mapping'),
    ('Environment & conservation', 'Change detection, land-use monitoring, environmental baseline mapping'),
    ('Utilities & energy', 'Asset mapping, right-of-way survey, corridor and route planning support'),
]
mkt = doc.add_table(rows=len(markets) + 1, cols=2)
mkt.style = 'Table Grid'
h0 = mkt.cell(0, 0); h0.text = ''
rh0 = h0.paragraphs[0].add_run('SECTOR'); rh0.bold = True; rh0.font.size = Pt(8.5); rh0.font.name='Consolas'; rh0.font.color.rgb = FAINT
set_cell_shading(h0, 'E3E8E0')
h1c = mkt.cell(0, 1); h1c.text = ''
rh1 = h1c.paragraphs[0].add_run('REPRESENTATIVE NEED'); rh1.bold = True; rh1.font.size = Pt(8.5); rh1.font.name='Consolas'; rh1.font.color.rgb = FAINT
set_cell_shading(h1c, 'E3E8E0')
for i, (sector, need) in enumerate(markets, start=1):
    c0 = mkt.cell(i, 0); c0.text = ''
    rc0 = c0.paragraphs[0].add_run(sector); rc0.bold = True; rc0.font.size = Pt(10); rc0.font.color.rgb = INK
    c1 = mkt.cell(i, 1); c1.text = ''
    rc1 = c1.paragraphs[0].add_run(need); rc1.font.size = Pt(10); rc1.font.color.rgb = INK_SOFT

doc.add_paragraph()
body('The underlying discipline is the same across every row above: capture accurate spatial data, apply engineering judgment, and make both available through tools the client keeps using after the project closes.', size=9.5, color=FAINT, italic=True)

hr()

# ---------------- 07 WHY LEVER ----------------
sheet_tag('07')
h2('Why Lever')
body('What the combined model makes possible that a single-discipline competitor cannot offer.', color=INK, size=12)

bullet("Every tool we ship has already run on a paid engagement before a client sees it — it was shaped by the constraints of an actual job, not a product roadmap meeting.", lead="Field-tested, not lab-built.")
bullet("No handoff between a surveyor, a software vendor, and a design engineer who have never spoken to each other — one team carries the work end to end.", lead="One accountable partner.")
bullet("Deliverables are provided in open, portable formats — a client can always leave, which is exactly why they tend to stay.", lead="Client-owned data, by default.")
bullet("Because services fund the tooling and the tooling accelerates the services, delivery speed and margin both improve with scale — an advantage a pure services firm or a pure software vendor cannot replicate alone.", lead="Gets faster with every project.")

hr()

# ---------------- 08 ENGAGEMENT ----------------
sheet_tag('08')
h2('Engagement Models')
body('Four ways to work with Lever, matched to how much of the loop a client wants to own.', color=INK, size=12)

models = [
    ('Project-based', 'Services engagement', 'A defined survey, mapping, or engineering scope with a fixed deliverable — the lowest-commitment way to work with us.'),
    ('Ongoing', 'Retained technical partner', 'Continuous GIS, data management, or engineering support for an organization with an ongoing pipeline of sites or assets.'),
    ('Self-serve', 'Tool & platform access', 'Direct access to a Lever tool — a dashboard, a processing pipeline, a QA module — for teams that want the software without the field service.'),
    ('Full loop', 'Build-operate', "Lever builds and operates the geospatial data infrastructure behind a client's ongoing operations — the deepest integration we offer."),
]
for tag, title, desc in models:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(tag.upper())
    r.bold = True
    r.font.size = Pt(9)
    r.font.name = 'Consolas'
    r.font.color.rgb = ACCENT
    h = doc.add_paragraph()
    h.paragraph_format.space_after = Pt(2)
    rh = h.add_run(title)
    rh.bold = True
    rh.font.size = Pt(11.5)
    rh.font.color.rgb = INK
    body(desc, size=10)

doc.add_page_break()

# ---------------- 09 VISION ----------------
sheet_tag('09 — LAST')
h2('Vision')
p = doc.add_paragraph()
r = p.add_run('The default partner for turning the physical world into decision-ready data.')
r.bold = True
r.font.size = Pt(18)
r.font.color.rgb = INK
p.paragraph_format.space_after = Pt(14)

body('Every sector on Sheet 06 runs on the same underlying work: measure the world accurately, apply engineering judgment to it, and keep it usable long after the first deliverable ships. Lever Geosystems is built to own that whole loop — not as a services firm that happens to write some code, and not as a software vendor that happens to take on fieldwork, but as one organization where the two make each other better. That is the bet, and it compounds with every project we take on.', size=11.5)

stamp = doc.add_paragraph()
sr = stamp.add_run('TECHNOLOGY · ENGINEERING · GEOSPATIAL')
sr.bold = True
sr.font.size = Pt(10)
sr.font.name = 'Consolas'
sr.font.color.rgb = ACCENT

doc.save('/home/noah/Dev/lever_geosystems/Lever_Geosystems_Value_Proposition.docx')
print('saved')
