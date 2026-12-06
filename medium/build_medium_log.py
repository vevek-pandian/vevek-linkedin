"""Jagged Map Medium stories log.

Run: python3 medium/build_medium_log.py  -> logs/Jagged_Map_Medium_Stories.xlsx
Edit STORIES / WEEKLY / LEARNINGS below (the weekly review appends rows here), then rebuild.
"""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "logs", "Jagged_Map_Medium_Stories.xlsx")

# id, title, subtitle, angle, publish date (UAE), US time, status, publication, topics, words, read min, images, pull quotes, paywall, AI note, edit URL, live URL, file
STORIES = [
    ("M01", "Your AI Bought the Wrong Thing. Your Bank Says That's Your Problem.",
     "AI shopping agents can find deals you'd never spot. Some of America's biggest banks just changed who pays when they get it wrong.",
     "AI shopping agents vs new bank terms", "2026-12-08 17:00", "Tue 8:00 am ET", "Scheduled", "Jagged Map",
     "AI Agent, Personal Finance, Money, Artificial Intelligence, Technology", 1262, 6, 5, 3, "Free", "No",
     "https://medium.com/p/8613cc0a1365/edit", "https://medium.com/jagged-map/8613cc0a1365", "medium/story-a-ai-shopping.html"),
    ("M02", "AI Isn't Coming for Your Job. It's Coming for Your First One.",
     "Most companies using AI are hiring, not firing. But when the cuts do come, young people are hit hardest. Every boss should be worried.",
     "AI and entry-level jobs", "2026-12-10 17:00", "Thu 8:00 am ET", "Scheduled", "Jagged Map",
     "Future Of Work, Careers, Leadership, Artificial Intelligence, Jobs", 1155, 6, 5, 3, "Free", "No",
     "https://medium.com/p/8e79672ee8f6/edit", "https://medium.com/jagged-map/8e79672ee8f6", "medium/story-b-first-jobs.html"),
]

# week ending, story id, views, reads, claps, responses, highlights, followers gained, earnings ($), notes
WEEKLY = []

# date, learning, action
LEARNINGS = [
    ("2026-12-06", "Study of top AI publications: winners have a clear position in the title, recent news, named people and numbers, and a takeaway. Plain language wins for non-technical readers.", "Built medium/MEDIUM_PLAYBOOK.md; all stories follow it."),
    ("2026-12-06", "Medium does not distribute mostly AI-generated writing and won't let it be paywalled.", "Stories stay free for now; Vevek reviews each one before it goes live."),
    ("2026-12-06", "First two drafts (jagged intelligence; AI code security) were too technical. Deleted before publishing.", "Replaced with M01 and M02 in plain language."),
    ("2026-12-06", "Weekly review: no story live yet (M01 goes out 8 Dec, M02 10 Dec), so there are no views, reads or follows to record. The browser was not available in the cloud review run.", "First real numbers next Sunday (13 Dec). M02 will be under 72 h old, so treat it as provisional."),
]

ARIAL = "Arial"
HEAD = Font(name=ARIAL, bold=True, color="FFFFFF", size=11)
BODY = Font(name=ARIAL, size=10)
INPUT = Font(name=ARIAL, size=10, color="0000FF")
TITLE = Font(name=ARIAL, bold=True, size=14)
NOTE = Font(name=ARIAL, italic=True, size=9, color="5B6370")
HFILL = PatternFill("solid", fgColor="0D1117")
BAND = PatternFill("solid", fgColor="F3F6FA")
YELLOW = PatternFill("solid", fgColor="FFF4C2")
thin = Side(style="thin", color="D9DEE5")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")


def header(ws, row, cols, widths):
    for i, (c, w) in enumerate(zip(cols, widths), 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font, cell.fill, cell.alignment, cell.border = HEAD, HFILL, Alignment(wrap_text=True, vertical="center"), BOX
        ws.column_dimensions[cell.column_letter].width = w
    ws.row_dimensions[row].height = 32
    ws.freeze_panes = ws.cell(row=row + 1, column=1)


wb = Workbook()

# ---- Stories ----
ws = wb.active
ws.title = "Stories"
ws["A1"] = "Jagged Map · Medium stories"; ws["A1"].font = TITLE
ws["A2"] = "One row per story. Blue text = typed values. Status options: Draft, Scheduled, Published, Deleted."; ws["A2"].font = NOTE
cols = ["ID", "Title", "Subtitle", "Angle", "Publish (UAE)", "US time", "Status", "Publication", "Topics",
        "Words", "Read (min)", "Images", "Pull quotes", "Paywall", "AI note", "Edit link", "Live link", "File"]
header(ws, 4, cols, [6, 44, 50, 26, 16, 14, 12, 13, 40, 8, 9, 8, 10, 9, 9, 34, 36, 30])
for r, row in enumerate(STORIES, 5):
    for c, v in enumerate(row, 1):
        cell = ws.cell(row=r, column=c, value=v)
        cell.font, cell.alignment, cell.border = BODY, WRAP, BOX
        if r % 2 == 0:
            cell.fill = BAND
    ws.row_dimensions[r].height = 60
last = 4 + max(len(STORIES), 1) + 30
dv = DataValidation(type="list", formula1='"Draft,Scheduled,Published,Deleted"', allow_blank=True)
ws.add_data_validation(dv); dv.add(f"G5:G{last}")

# ---- Weekly performance ----
wp = wb.create_sheet("Weekly performance")
wp["A1"] = "Weekly performance (filled every Sunday from Medium stats)"; wp["A1"].font = TITLE
wp["A2"] = "Blue cells are copied from medium.com/me/stats. Read ratio and the title of each story are formulas."; wp["A2"].font = NOTE
cols = ["Week ending", "Story ID", "Title", "Views", "Reads", "Read ratio", "Claps", "Responses",
        "Highlights", "Followers gained", "Earnings ($)", "What we learned"]
header(wp, 4, cols, [13, 9, 44, 9, 9, 11, 9, 11, 11, 11, 12, 50])
first = 5
rows = WEEKLY or [("", "", None, None, None, None, None, None, None, "")]
for i, w in enumerate(rows):
    r = first + i
    vals = [w[0], w[1], None, w[2], w[3], None, w[4], w[5], w[6], w[7], w[8], w[9]]
    for c, v in enumerate(vals, 1):
        cell = wp.cell(row=r, column=c, value=v)
        cell.font, cell.border, cell.alignment = (INPUT if c in (1, 2, 4, 5, 7, 8, 9, 10, 11) else BODY), BOX, WRAP
    wp.cell(row=r, column=3, value=f'=IFERROR(INDEX(Stories!$B:$B,MATCH(B{r},Stories!$A:$A,0)),"")').font = BODY
    wp.cell(row=r, column=6, value=f'=IFERROR(E{r}/D{r},"")').number_format = "0.0%"
    for c in (4, 5, 7, 8, 9, 10):
        wp.cell(row=r, column=c).number_format = "#,##0"
    wp.cell(row=r, column=11).number_format = "$#,##0.00"
# example row (above the header, so totals ignore it)
for c, v in enumerate(["e.g. 2026-12-13", "M01", "(auto)", 1200, 540, "45%", 85, 6, 4, 22, 3.40, "Example only. Title click rate looked strong; keep money-angle titles."], 1):
    cell = wp.cell(row=3, column=c, value=v); cell.font = NOTE
wp.conditional_formatting.add(f"F{first}:F{first+200}", CellIsRule(operator="lessThan", formula=["0.3"], fill=PatternFill("solid", fgColor="FDE2E2")))
wp.conditional_formatting.add(f"F{first}:F{first+200}", CellIsRule(operator="greaterThanOrEqual", formula=["0.45"], fill=PatternFill("solid", fgColor="DDF3E4")))

# ---- Summary ----
sm = wb.create_sheet("Summary")
sm["A1"] = "Summary"; sm["A1"].font = TITLE
items = [
    ("Stories logged", '=COUNTA(Stories!A5:A500)'),
    ("Published", '=COUNTIF(Stories!G5:G500,"Published")'),
    ("Scheduled", '=COUNTIF(Stories!G5:G500,"Scheduled")'),
    ("Total views", "=SUM('Weekly performance'!D5:D500)"),
    ("Total reads", "=SUM('Weekly performance'!E5:E500)"),
    ("Overall read ratio", "=IFERROR(B7/B6,\"\")"),
    ("Followers gained", "=SUM('Weekly performance'!J5:J500)"),
    ("Earnings ($)", "=SUM('Weekly performance'!K5:K500)"),
    ("Target read ratio", 0.45),
]
for i, (k, v) in enumerate(items, 3):
    sm.cell(row=i, column=1, value=k).font = BODY
    cell = sm.cell(row=i, column=2, value=v); cell.font = BODY
    if k in ("Overall read ratio", "Target read ratio"):
        cell.number_format = "0.0%"
    elif k == "Earnings ($)":
        cell.number_format = "$#,##0.00"
    else:
        cell.number_format = "#,##0"
sm["B11"].font = INPUT; sm["B11"].fill = YELLOW
sm["C11"] = "Assumption: aim for 45%+ reads/views (Medium editors cite 40%+ as healthy)."; sm["C11"].font = NOTE
sm.column_dimensions["A"].width = 22; sm.column_dimensions["B"].width = 14; sm.column_dimensions["C"].width = 60

# ---- Learnings ----
ln = wb.create_sheet("Learnings")
ln["A1"] = "What we learned, week by week"; ln["A1"].font = TITLE
header(ln, 3, ["Date", "Learning", "Action"], [12, 70, 50])
for r, row in enumerate(LEARNINGS, 4):
    for c, v in enumerate(row, 1):
        cell = ln.cell(row=r, column=c, value=v); cell.font, cell.alignment, cell.border = BODY, WRAP, BOX
    ln.row_dimensions[r].height = 45

wb.save(OUT)
print(OUT)
