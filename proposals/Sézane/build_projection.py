# -*- coding: utf-8 -*-
"""
Build Sézane RED operations full-P&L projection model (.xlsx).
Live formulas reference the Assumptions sheet so every input is editable.
Source data: walkthechat_proposal_library/quotation/2026_red_operations_quotation_red.xlsx
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, NamedStyle
from openpyxl.utils import get_column_letter

OUT = "Sézane-RED-projection-v1.xlsx"

# ---------- palette ----------
INK      = "1A1A2E"   # near-black headings
BAND     = "EFEFF4"   # band header fill
SUBHEAD  = "D9DADC"   # section fill
INPUTFILL= "FFF3C4"   # editable input cells (yellow)
QUOTEFILL= "DCE6F5"   # quotation-derived input (blue)
TOTALFILL= "1A1A2E"   # dark total rows
GREEN    = "1E7F4F"
RED      = "B00020"
GREY     = "6B6B76"

thin = Side(style="thin", color="C9CAD2")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

def font(sz=11, b=False, color="1A1A2E", italic=False):
    return Font(name="Calibri", size=sz, bold=b, color=color, italic=italic)

EUR = u'#,##0_-;[Red]-#,##0'
EUR0 = u'€#,##0'
NUM = u'#,##0'
NUM1 = u'#,##0.0'
PCT = u'0.0%'
PCT2 = u'0.00%'
X2 = u'0.00"x"'

# month columns: B..M = M1..M12 (2..13); N = Year-1 total (14)
MONTHS = 12
FIRST_C = 2
LAST_C = FIRST_C + MONTHS - 1      # 13
TOTAL_C = LAST_C + 1               # 14
COLT = get_column_letter(TOTAL_C)  # 'N'

def cl(c):  # column letter
    return get_column_letter(c)

wb = openpyxl.Workbook()

# ============================================================
# SHEET: Assumptions  (build first so we can capture addresses)
# ============================================================
A = wb.active
A.title = "Assumptions"
A.sheet_view.showGridLines = False
A.column_dimensions['A'].width = 46
A.column_dimensions['B'].width = 14
A.column_dimensions['C'].width = 14
A.column_dimensions['D'].width = 40

addr = {}  # name -> "Assumptions!$B$r"
def aref(name):
    return addr[name]

r = 1
A.cell(r,1,"SÉZANE × WALKTHECHAT — RED OPERATIONS PROJECTION").font = font(16,True,INK)
r += 1
A.cell(r,1,"Assumptions. Edit the highlighted cells; every number on the other sheets recalculates.").font = font(11,False,GREY,italic=True)
r += 2

def section(title):
    global r
    c = A.cell(r,1,title); c.font = font(12,True,"FFFFFF")
    for col in range(1,5):
        A.cell(r,col).fill = PatternFill("solid", fgColor=INK)
    r += 1

def put(name, label, value, second=None, note="", fmt=NUM, fill=INPUTFILL):
    """Write an assumption row, register B-cell address under `name`."""
    global r
    A.cell(r,1,label).font = font(11)
    vc = A.cell(r,2,value)
    vc.font = font(11,True); vc.fill = PatternFill("solid", fgColor=fill)
    vc.number_format = fmt; vc.border = border; vc.alignment = Alignment(horizontal="right")
    if second is not None:
        sc = A.cell(r,3,second)
        sc.font = font(11); sc.fill = PatternFill("solid", fgColor="ECECEC")
        sc.number_format = fmt; sc.border = border; sc.alignment = Alignment(horizontal="right")
    if note:
        A.cell(r,4,note).font = font(10,False,GREY,italic=True)
    addr[name] = f"Assumptions!$B${r}"
    addr[name+"_2"] = f"Assumptions!$C${r}"
    r += 1

def label_only(text):
    global r
    A.cell(r,1,text).font = font(10,True,GREY)
    r += 1

section("A.  QUOTATION INPUTS  (from the 2026 RED operations quotation)")
put("fx",      "FX rate (RMB per €1)",                 7.21, None, "Quotation · Indicator sheet", NUM1, QUOTEFILL)
put("tax",     "Tax rate (on WTC service fees)",       0.06, None, "Quotation · applied to ops/seeding/campaign/ads fees", PCT, QUOTEFILL)
put("adsfee",  "Ads management fee",                   0.15, None, "Quotation · % of ad spend", PCT, QUOTEFILL)
put("campfee", "Campaign management fee",              0.20, None, "Quotation · % of influencer-campaign budget", PCT, QUOTEFILL)
label_only("Media unit costs (RMB) — col B = WalktheChat goal (used by quotation); col C = conservative est.")
A.cell(r-0,3)  # noop
# header for the two columns
A.cell(r,2,"goal").font = font(10,True,GREY); A.cell(r,2).alignment=Alignment(horizontal="right")
A.cell(r,3,"conserv.").font = font(10,True,GREY); A.cell(r,3).alignment=Alignment(horizontal="right")
r += 1
put("cpm", "Ads CPM — RMB / 1,000 impressions", 50, 55, "Quotation · Indicator", NUM1, QUOTEFILL)
put("cpv", "Ads CPV — RMB / view",              0.7, 1.0, "Quotation · Indicator", NUM1, QUOTEFILL)
put("cpe", "Ads CPE — RMB / engagement",        5.5, 8.0, "Quotation · Indicator", NUM1, QUOTEFILL)
put("cpf", "Ads CPF — RMB / new follower",      40, 50,  "Quotation · Indicator", NUM1, QUOTEFILL)
put("infl_impr", "Influencer campaign impressions per €1", 8.3, None, "Quotation · =budget×8.3", NUM1, QUOTEFILL)
put("infl_eng",  "Influencer campaign engagement per €1",  0.4, None, "Quotation · =budget/2.5", NUM1, QUOTEFILL)
put("red_comm",  "RED store commission on GMV",   0.05, None, "Quotation · Store sheet note", PCT, QUOTEFILL)
put("pay_fee",   "RED payment fee on GMV",        0.007, None, "Quotation · platform requirement", PCT, QUOTEFILL)
r += 1

section("B.  SALES FUNNEL  (WalktheChat estimates — NOT in the quotation; tune freely)")
put("aov",     "Average order value (€)",          120, None, "Estimate · Sézane contemporary basket", NUM, INPUTFILL)
put("gm",      "Product gross margin",             0.62, None, "Estimate · apparel DTC", PCT, INPUTFILL)
put("seed_exp","Seeding exposures per KOL / month", 4000, None, "Estimate · mid-tier RED creators", NUM, INPUTFILL)
put("seed_kol","Seeding KOLs / month",              15, None, "Quotation scope (15 KOL/mo)", NUM, QUOTEFILL)
put("seed_eng","Seeding engagement rate",           0.03, None, "Estimate", PCT, INPUTFILL)
label_only("Ramps — value at Month 1 (start) → Month 12 (end); linearly interpolated across the year")
A.cell(r,2,"M1 start").font=font(10,True,GREY); A.cell(r,2).alignment=Alignment(horizontal="right")
A.cell(r,3,"M12 end").font=font(10,True,GREY); A.cell(r,3).alignment=Alignment(horizontal="right")
r += 1
put("ctr",  "Reach → store-visit rate (CTR)",       0.005, 0.014, "Estimate · cold audience warms over year", PCT2, INPUTFILL)
put("conv", "Store-visit → order conversion",       0.006, 0.016, "Estimate · store matures over year",     PCT2, INPUTFILL)
put("fpr",  "Follower monthly repeat-purchase rate",0.010, 0.030, "Estimate · owned-audience demand",       PCT2, INPUTFILL)
r += 1

section("C.  STORE SETUP & RECURRING (from quotation — Option 1: RED Note cross-border store)")
put("st_create", "RED store creation (one-time)",        1000, None, "Quotation · Store", NUM, QUOTEFILL)
put("st_design",  "Store product upload & design, 50 SKU (one-time)", 3000, None, "Quotation · Store", NUM, QUOTEFILL)
put("st_op",     "RED store operation / month",          900, None, "Quotation · Store", NUM, QUOTEFILL)
put("st_cs",     "RED store customer service / month",   500, None, "Quotation · Store", NUM, QUOTEFILL)
put("st_conn",   "Shopify ↔ RED connector / month (optional)", 600, None, "Quotation · set 0 to exclude", NUM, INPUTFILL)
put("st_dep",    "RED Note deposit (refundable, memo)",  800, None, "Quotation · refundable, excluded from cost", NUM, QUOTEFILL)
r += 1

section("D.  MARKETING PLAN (from quotation — monthly €, before tax)")
put("oa_setup",  "RED OA setup fee (one-time, Month 1)", 1000, None, "Quotation · row 2", NUM, QUOTEFILL)
put("acct_mgmt", "Account management & strategy / month", 1500, None, "Quotation · row 3 (unlabeled in source; untaxed)", NUM, QUOTEFILL)
put("oa_op",     "Official account operation, 12 posts / month", 3000, None, "Quotation · row 4", NUM, QUOTEFILL)
put("seeding",   "Influencer seeding, 15 KOL / month",   1500, None, "Quotation · row 5", NUM, QUOTEFILL)
r += 1
label_only("Monthly influencer-campaign budget (€) — starts Month 3 in the quotation")
camp_row0 = r
A.cell(r,1,"Influencer campaign budget by month →").font = font(11)
camp_vals = [0,0,3000,3000,3000,3000,3000,3000,3000,3000,3000,3000]
for i,v in enumerate(camp_vals):
    cc = A.cell(r, 2+i, v)
    cc.font = font(10,True); cc.fill = PatternFill("solid", fgColor=INPUTFILL)
    cc.number_format = NUM; cc.border = border; cc.alignment=Alignment(horizontal="right")
addr["camp_bymonth"] = r   # row number; columns B.. = M1..
r += 1
label_only("Monthly ad spend (€) — ramps 0 → 1,000 → 1,500 → 2,000 in the quotation")
ads_row0 = r
A.cell(r,1,"Ad spend by month →").font = font(11)
ads_vals = [0,1000,1000,1000,1500,1500,1500,1500,2000,2000,2000,2000]
for i,v in enumerate(ads_vals):
    cc = A.cell(r, 2+i, v)
    cc.font = font(10,True); cc.fill = PatternFill("solid", fgColor=INPUTFILL)
    cc.number_format = NUM; cc.border = border; cc.alignment=Alignment(horizontal="right")
addr["ads_bymonth"] = r
r += 1
A.cell(r,1,"(Month columns above: B=M1 … M=M12. Edit any month.)").font = font(9,False,GREY,italic=True)

# legend
r += 2
A.cell(r,1,"Legend:").font=font(10,True,GREY); r+=1
c=A.cell(r,1,"   blue = taken from the quotation"); c.font=font(10,False,GREY)
A.cell(r,2).fill=PatternFill("solid",fgColor=QUOTEFILL); A.cell(r,2).border=border; r+=1
c=A.cell(r,1,"   yellow = WalktheChat estimate, tune freely"); c.font=font(10,False,GREY)
A.cell(r,2).fill=PatternFill("solid",fgColor=INPUTFILL); A.cell(r,2).border=border; r+=1

CAMP_ROW = addr["camp_bymonth"]
ADS_ROW  = addr["ads_bymonth"]

# ============================================================
# SHEET: Projection (the 12-month engine)
# ============================================================
P = wb.create_sheet("12-Month Projection")
P.sheet_view.showGridLines = False
P.column_dimensions['A'].width = 38
for c in range(FIRST_C, TOTAL_C+1):
    P.column_dimensions[cl(c)].width = 11.5
P.freeze_panes = "B5"

pr = 1
P.cell(pr,1,"SÉZANE — RED OPERATIONS 12-MONTH PROJECTION").font = font(15,True,INK)
pr += 1
P.cell(pr,1,"All € unless noted. Costs from quotation; sales funnel from Assumptions (estimates). Year-1 = launch / brand-building.").font = font(10,False,GREY,italic=True)
pr += 2

# header row of months
hdr = pr
P.cell(hdr,1,"").fill = PatternFill("solid", fgColor=INK)
for i in range(MONTHS):
    c = P.cell(hdr, FIRST_C+i, f"Month {i+1}")
    c.font = font(10,True,"FFFFFF"); c.fill = PatternFill("solid", fgColor=INK)
    c.alignment = Alignment(horizontal="right")
tc = P.cell(hdr, TOTAL_C, "Year 1")
tc.font = font(10,True,"FFFFFF"); tc.fill = PatternFill("solid", fgColor=INK)
tc.alignment = Alignment(horizontal="right")
pr += 1

prow = {}  # name -> row number in Projection

def bandhead(title):
    global pr
    for c in range(1, TOTAL_C+1):
        P.cell(pr,c).fill = PatternFill("solid", fgColor=SUBHEAD)
    cc = P.cell(pr,1,title); cc.font = font(11,True,INK)
    pr += 1

def line(name, label, formula_fn, fmt=EUR, total="sum", bold=False, dark=False,
         color=None, indent=True, totalfmt=None):
    """formula_fn(c) returns formula string (without '=') for month column c.
       total: 'sum' | 'last' | 'avg' | None | a formula string fn for col N."""
    global pr
    prow[name] = pr   # register first so cumulative rows can self-reference
    lc = P.cell(pr,1, ("   " if indent else "")+label)
    lc.font = font(10, bold, color or ("FFFFFF" if dark else INK))
    if dark:
        for c in range(1, TOTAL_C+1):
            P.cell(pr,c).fill = PatternFill("solid", fgColor=TOTALFILL)
    for i in range(MONTHS):
        c = FIRST_C+i
        cell = P.cell(pr, c, "="+formula_fn(c))
        cell.number_format = fmt
        cell.font = font(10, bold, color or ("FFFFFF" if dark else INK))
        cell.alignment = Alignment(horizontal="right")
    # total column
    tcell = P.cell(pr, TOTAL_C)
    rng = f"{cl(FIRST_C)}{pr}:{cl(LAST_C)}{pr}"
    if total == "sum":
        tcell.value = f"=SUM({rng})"
    elif total == "last":
        tcell.value = f"={cl(LAST_C)}{pr}"
    elif total == "avg":
        tcell.value = f"=AVERAGE({rng})"
    elif callable(total):
        tcell.value = "="+total(pr)
    elif total is None:
        tcell.value = None
    else:
        tcell.value = total
    tcell.number_format = totalfmt or fmt
    tcell.font = font(10, True, color or ("FFFFFF" if dark else INK))
    tcell.alignment = Alignment(horizontal="right")
    pr += 1

def blank():
    global pr
    pr += 1

# ramp helper: linear interp between start (B) and end (C) assumption cells
def ramp(name, c):
    frac = (c - FIRST_C) / (MONTHS - 1)
    return f"({aref(name)}+({aref(name+'_2')}-{aref(name)})*{frac:.6f})"

# ----- BAND 1: INVESTMENT -----
bandhead("INVESTMENT  (€, from quotation)")
line("oa_setup", "RED OA setup fee (one-time)",
     lambda c: (f"{aref('oa_setup')}" if c==FIRST_C else "0"))
line("acct", "Account management & strategy",
     lambda c: f"{aref('acct_mgmt')}")
line("oa_op", "Official account operation (12 posts/mo)",
     lambda c: f"{aref('oa_op')}")
line("seeding", "Influencer seeding (15 KOL/mo)",
     lambda c: f"{aref('seeding')}")
line("camp", "Influencer campaign budget",
     lambda c: f"Assumptions!{cl(c)}${CAMP_ROW}")
line("campmgmt", "Campaign management (20%)",
     lambda c: f"Assumptions!{cl(c)}${CAMP_ROW}*{aref('campfee')}")
line("ads", "Ad spend",
     lambda c: f"Assumptions!{cl(c)}${ADS_ROW}")
line("adsmgmt", "Ads management (15%)",
     lambda c: f"Assumptions!{cl(c)}${ADS_ROW}*{aref('adsfee')}")
# tax = 6% of (oa_op + seeding + camp + campmgmt + ads + adsmgmt)  -- matches quotation
def tax_f(c):
    L=cl(c)
    return (f"({L}{prow['oa_op']}+{L}{prow['seeding']}+{L}{prow['camp']}+"
            f"{L}{prow['campmgmt']}+{L}{prow['ads']}+{L}{prow['adsmgmt']})*{aref('tax')}")
line("tax", "Tax (6% on service fees)", tax_f)
# store
line("st_setup", "RED store setup (one-time)",
     lambda c: (f"({aref('st_create')}+{aref('st_design')})" if c==FIRST_C else "0"))
line("st_run", "RED store operation + service + connector",
     lambda c: f"({aref('st_op')}+{aref('st_cs')}+{aref('st_conn')})")
# total investment
def totinv_f(c):
    L=cl(c)
    rows=['oa_setup','acct','oa_op','seeding','camp','campmgmt','ads','adsmgmt','tax','st_setup','st_run']
    return "+".join(f"{L}{prow[x]}" for x in rows)
line("tot_inv", "TOTAL INVESTMENT", totinv_f, bold=True, dark=True, indent=False)
line("cum_inv", "Cumulative investment",
     lambda c: (f"{cl(c)}{prow['tot_inv']}" if c==FIRST_C
                else f"{cl(c-1)}{prow['cum_inv']}+{cl(c)}{prow['tot_inv']}"),
     total="last")
P.cell(pr,1,"   memo: refundable RED Note deposit (Month 1)").font=font(9,False,GREY,italic=True)
P.cell(pr,FIRST_C, f"={aref('st_dep')}").number_format=EUR
P.cell(pr,FIRST_C).font=font(9,False,GREY,italic=True); P.cell(pr,FIRST_C).alignment=Alignment(horizontal="right")
pr += 1
blank()

# ----- BAND 2: MEDIA OUTPUT FORECAST -----
bandhead("MEDIA OUTPUT FORECAST  (driven by ad spend & campaign budget)")
line("ads_impr", "RED ad impressions",
     lambda c: f"Assumptions!{cl(c)}${ADS_ROW}/{aref('cpm')}*1000*{aref('fx')}", fmt=NUM)
line("ads_eng", "RED ad engagements",
     lambda c: f"Assumptions!{cl(c)}${ADS_ROW}/{aref('cpe')}*{aref('fx')}", fmt=NUM)
line("new_foll", "New OA followers (from ads)",
     lambda c: f"Assumptions!{cl(c)}${ADS_ROW}/{aref('cpf')}*{aref('fx')}", fmt=NUM)
line("cum_foll", "Cumulative OA followers",
     lambda c: (f"{cl(c)}{prow['new_foll']}" if c==FIRST_C
                else f"{cl(c-1)}{prow['cum_foll']}+{cl(c)}{prow['new_foll']}"),
     fmt=NUM, total="last")
line("infl_impr", "Influencer campaign impressions",
     lambda c: f"Assumptions!{cl(c)}${CAMP_ROW}*{aref('infl_impr')}", fmt=NUM)
line("infl_eng", "Influencer campaign engagements",
     lambda c: f"Assumptions!{cl(c)}${CAMP_ROW}*{aref('infl_eng')}", fmt=NUM)
line("seed_exp", "Seeding exposures",
     lambda c: f"{aref('seed_kol')}*{aref('seed_exp')}", fmt=NUM)
line("seed_eng", "Seeding engagements",
     lambda c: f"{cl(c)}{prow['seed_exp']}*{aref('seed_eng')}", fmt=NUM)
def reach_f(c):
    L=cl(c); return f"{L}{prow['ads_impr']}+{L}{prow['infl_impr']}+{L}{prow['seed_exp']}"
line("reach", "TOTAL REACH (impressions)", reach_f, fmt=NUM, bold=True)
def eng_f(c):
    L=cl(c); return f"{L}{prow['ads_eng']}+{L}{prow['infl_eng']}+{L}{prow['seed_eng']}"
line("eng", "TOTAL ENGAGEMENT", eng_f, fmt=NUM, bold=True)
blank()

# ----- BAND 3: SALES FUNNEL -----
bandhead("SALES FUNNEL → GMV  (€; funnel rates from Assumptions)")
line("ctr", "Reach → store-visit rate", lambda c: ramp("ctr",c), fmt=PCT2, total="avg")
line("visits", "Store visits",
     lambda c: f"{cl(c)}{prow['reach']}*{cl(c)}{prow['ctr']}", fmt=NUM)
line("conv", "Visit → order conversion", lambda c: ramp("conv",c), fmt=PCT2, total="avg")
line("new_orders", "New-customer orders",
     lambda c: f"{cl(c)}{prow['visits']}*{cl(c)}{prow['conv']}", fmt=NUM)
line("fpr", "Follower repeat-purchase rate", lambda c: ramp("fpr",c), fmt=PCT2, total="avg")
line("owned_orders", "Repeat orders (from followers)",
     lambda c: ("0" if c==FIRST_C
                else f"{cl(c-1)}{prow['cum_foll']}*{cl(c)}{prow['fpr']}"), fmt=NUM)
line("orders", "TOTAL ORDERS",
     lambda c: f"{cl(c)}{prow['new_orders']}+{cl(c)}{prow['owned_orders']}", fmt=NUM, bold=True)
line("gmv", "GMV — gross merchandise value",
     lambda c: f"{cl(c)}{prow['orders']}*{aref('aov')}", fmt=EUR, bold=True)
line("cum_gmv", "Cumulative GMV",
     lambda c: (f"{cl(c)}{prow['gmv']}" if c==FIRST_C
                else f"{cl(c-1)}{prow['cum_gmv']}+{cl(c)}{prow['gmv']}"), fmt=EUR, total="last")
blank()

# ----- BAND 4: P&L -----
bandhead("RED CHANNEL P&L  (Sézane view, €)")
line("pl_gmv", "GMV (gross sales)", lambda c: f"{cl(c)}{prow['gmv']}", fmt=EUR)
line("pl_comm", "less RED commission (5%)",
     lambda c: f"-{cl(c)}{prow['gmv']}*{aref('red_comm')}", fmt=EUR, color=RED)
line("pl_pay", "less payment fee (0.7%)",
     lambda c: f"-{cl(c)}{prow['gmv']}*{aref('pay_fee')}", fmt=EUR, color=RED)
line("pl_cogs", "less COGS",
     lambda c: f"-{cl(c)}{prow['gmv']}*(1-{aref('gm')})", fmt=EUR, color=RED)
def gp_f(c):
    L=cl(c); return f"{L}{prow['pl_gmv']}+{L}{prow['pl_comm']}+{L}{prow['pl_pay']}+{L}{prow['pl_cogs']}"
line("pl_gp", "Gross profit (after fees & COGS)", gp_f, fmt=EUR, bold=True)
line("pl_inv", "less total RED investment",
     lambda c: f"-{cl(c)}{prow['tot_inv']}", fmt=EUR, color=RED)
line("pl_net", "NET CONTRIBUTION", lambda c: f"{cl(c)}{prow['pl_gp']}+{cl(c)}{prow['pl_inv']}",
     fmt=EUR, bold=True, dark=True, indent=False)
line("pl_cum", "Cumulative net contribution",
     lambda c: (f"{cl(c)}{prow['pl_net']}" if c==FIRST_C
                else f"{cl(c-1)}{prow['pl_cum']}+{cl(c)}{prow['pl_net']}"), fmt=EUR, total="last", bold=True)
blank()

# ----- BAND 5: KPIs -----
bandhead("KEY RATIOS")
line("kpi_roas", "ROAS (GMV ÷ investment)",
     lambda c: f"IF({cl(c)}{prow['tot_inv']}=0,0,{cl(c)}{prow['gmv']}/{cl(c)}{prow['tot_inv']})",
     fmt=X2, total=lambda tr: f"IF({COLT}{prow['tot_inv']}=0,0,{COLT}{prow['gmv']}/{COLT}{prow['tot_inv']})", totalfmt=X2)
line("kpi_croas", "Cumulative ROAS",
     lambda c: f"IF({cl(c)}{prow['cum_inv']}=0,0,{cl(c)}{prow['cum_gmv']}/{cl(c)}{prow['cum_inv']})",
     fmt=X2, total="last", totalfmt=X2)
line("kpi_cac", "CAC (investment ÷ new orders)",
     lambda c: f"IF({cl(c)}{prow['new_orders']}=0,0,{cl(c)}{prow['tot_inv']}/{cl(c)}{prow['new_orders']})",
     fmt=EUR, total=lambda tr: f"IF(SUM({cl(FIRST_C)}{prow['new_orders']}:{cl(LAST_C)}{prow['new_orders']})=0,0,{COLT}{prow['tot_inv']}/SUM({cl(FIRST_C)}{prow['new_orders']}:{cl(LAST_C)}{prow['new_orders']}))", totalfmt=EUR)

# ============================================================
# SHEET: Summary
# ============================================================
S = wb.create_sheet("Summary", 0)  # make it the first sheet
S.sheet_view.showGridLines = False
S.column_dimensions['A'].width = 4
S.column_dimensions['B'].width = 40
S.column_dimensions['C'].width = 20
S.column_dimensions['D'].width = 4
S.column_dimensions['E'].width = 40
S.column_dimensions['F'].width = 20

sr = 2
S.cell(sr,2,"SÉZANE × WALKTHECHAT").font = font(20,True,INK)
sr += 1
S.cell(sr,2,"RED operations — Year-1 projection").font = font(14,False,GREY)
sr += 1
S.cell(sr,2,"Full P&L built on the 2026 RED operations quotation. Currency: EUR.").font = font(10,False,GREY,italic=True)
sr += 2

PJ = "'12-Month Projection'"
def kpi(row, col, label, ref, fmt, note=""):
    lc = S.cell(row, col, label); lc.font = font(11,False,GREY)
    vc = S.cell(row+1, col, "="+ref); vc.font = font(22,True,INK); vc.number_format = fmt
    if note:
        S.cell(row+2, col, note).font = font(9,False,GREY,italic=True)

# headline cards (two columns: B and E)
start = sr
kpi(start, 2, "TOTAL YEAR-1 INVESTMENT", f"{PJ}!{COLT}{prow['tot_inv']}", EUR0, "marketing + RED store, incl. tax")
kpi(start, 5, "PROJECTED YEAR-1 GMV", f"{PJ}!{COLT}{prow['gmv']}", EUR0, "gross merchandise value")
start += 4
kpi(start, 2, "TOTAL ORDERS (Year 1)", f"{PJ}!{COLT}{prow['orders']}", NUM, "new + repeat")
kpi(start, 5, "GROSS PROFIT (Year 1)", f"{PJ}!{COLT}{prow['pl_gp']}", EUR0, "after platform fees & COGS")
start += 4
kpi(start, 2, "NET CONTRIBUTION (Year 1)", f"{PJ}!{COLT}{prow['pl_net']}", EUR0, "gross profit minus all investment")
kpi(start, 5, "EXIT ROAS (Month 12)", f"{PJ}!{cl(LAST_C)}{prow['kpi_roas']}", X2, "GMV ÷ investment in final month")
start += 4
kpi(start, 2, "OA FOLLOWERS (end of Year 1)", f"{PJ}!{cl(LAST_C)}{prow['cum_foll']}", NUM, "owned audience built")
kpi(start, 5, "TOTAL REACH (Year 1)", f"{PJ}!{COLT}{prow['reach']}", NUM, "impressions across ads, KOL, seeding")
start += 4
kpi(start, 2, "BLENDED CAC (Year 1)", f"{PJ}!{COLT}{prow['kpi_cac']}", EUR0, "investment ÷ new-customer orders")
kpi(start, 5, "YEAR-1 ROAS (blended)", f"{PJ}!{COLT}{prow['kpi_roas']}", X2, "full-year GMV ÷ full-year investment")
start += 4

# narrative
S.cell(start,2,"How to read this").font = font(12,True,INK)
start += 1
notes = [
 "Year 1 is a launch and brand-building year: the store opens cold and the audience warms over 12 months,",
 "so blended ROAS is below 1.0. The exit-month ROAS and the owned follower base are the leading indicators",
 "for Year 2, when the recurring follower demand compounds against a largely fixed operating cost.",
 "",
 "Costs are taken verbatim from the quotation. The sales funnel (CTR, conversion, AOV, repeat rate) are",
 "WalktheChat estimates — open the Assumptions sheet and tune the yellow cells to model best / worst cases.",
]
for n in notes:
    S.cell(start,2,n).font = font(10,False,GREY); start += 1

# ============================================================
# SHEET: Read me  (last)
# ============================================================
R = wb.create_sheet("Read me")
R.sheet_view.showGridLines = False
R.column_dimensions['A'].width = 110
rr = 2
def txt(s, sz=11, b=False, color=INK, it=False):
    global rr
    R.cell(rr,1,s).font = font(sz,b,color,it); rr += 1
txt("SÉZANE × WalktheChat — RED operations projection model", 16, True)
txt("")
txt("WHAT THIS IS", 12, True)
txt("A full-P&L, GMV and ROI projection for running Sézane's RED (Xiaohongshu) operations for 12 months,")
txt("built directly on the 2026 RED operations quotation (marketing plan + RED Note store).")
txt("")
txt("SHEETS", 12, True)
txt("• Summary — Year-1 headline numbers. Read this first.")
txt("• 12-Month Projection — the engine. Five bands: Investment, Media output, Sales funnel, P&L, Key ratios.")
txt("• Assumptions — every input. Blue cells come from the quotation; yellow cells are WalktheChat estimates.")
txt("    Edit any cell and the whole model recalculates.")
txt("")
txt("WHAT COMES FROM THE QUOTATION (fixed facts)", 12, True)
txt("• Monthly fees: OA setup €1,000 once; account mgmt €1,500; OA operation €3,000; seeding €1,500;")
txt("    influencer campaign budget €3,000/mo from Month 3; campaign mgmt 20%; ads ramp €1,000→2,000; ads mgmt 15%; tax 6%.")
txt("• Media unit costs (WalktheChat goal): CPM 50, CPV 0.7, CPE 5.5, CPF 40 RMB; FX 7.21. Influencer impr = budget×8.3.")
txt("• RED store: creation €1,000 + design €3,000 one-time; operation €900 + service €500 + connector €600 /mo;")
txt("    refundable deposit €800; RED commission 5% + payment 0.7% on sales.")
txt("• Year-1 marketing total with tax ≈ €135,123 (matches the quotation). Store adds ≈ €28,000 (ex. refundable deposit).")
txt("")
txt("WHAT IS A WALKTHECHAT ESTIMATE (tune these)", 12, True)
txt("• Average order value €120; gross margin 62%; seeding 4,000 exposures/KOL.")
txt("• Funnel ramps over the year: reach→visit 0.5%→1.4%; visit→order 0.6%→1.6%; follower repeat-purchase 1.0%→3.0%.")
txt("These are not in the quotation. They are reasonable launch assumptions for a contemporary fashion brand on RED.")
txt("Change them on the Assumptions sheet to model scenarios.")
txt("")
txt("MODELLING LOGIC", 12, True)
txt("Reach (ads + influencer + seeding) × CTR = store visits × conversion = new-customer orders.")
txt("Cumulative followers × monthly repeat-purchase rate = repeat orders. Orders × AOV = GMV.")
txt("P&L: GMV − RED commission − payment fee − COGS = gross profit; − total investment = net contribution.")
txt("")
txt("Source file: walkthechat_proposal_library/quotation/2026_red_operations_quotation_red.xlsx", 10, False, GREY, True)
txt("Built for review. All figures projected; actuals will vary with creative, product and seasonality.", 10, False, GREY, True)

# recalc on load
try:
    wb.calculation.fullCalcOnLoad = True
except Exception as e:
    print("calc flag:", e)

wb.save(OUT)
print("WROTE", OUT)
print("prow keys:", sorted(prow.keys()))
