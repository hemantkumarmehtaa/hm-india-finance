#!/usr/bin/env python3
"""Tally Trial Balance -> draft Indian financial statements (Excel, live formulas).

TB file (.xlsx/.csv) columns, header in row 1:
  ledger, group, cur_dr, cur_cr, prev_dr, prev_cr
`group` must be Tally's reserved (primary) group, e.g. Sundry Debtors, Indirect Expenses.
Optional map file (.csv): ledger,line   (line codes: see S8 of Statements_Workflow.md)
"""
import argparse, csv, re, sys
from collections import defaultdict
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L

GROUP = {
 'capital account':'CAP','reserves & surplus':'RES','retained earnings':'RES','profit & loss a/c':'RES',
 'loans (liability)':'LTB','secured loans':'LTB','unsecured loans':'LTB','bank od a/c':'STB','bank occ a/c':'STB',
 'current liabilities':'OCL','duties & taxes':'OCL','provisions':'STP','sundry creditors':'TPO',
 'fixed assets':'PPE','investments':'NCI','current assets':'OCA','bank accounts':'CASH','cash-in-hand':'CASH',
 'deposits (asset)':'LTLA','loans & advances (asset)':'STLA','stock-in-hand':'INV','sundry debtors':'TR',
 'misc. expenses (asset)':'OCA',
 'sales accounts':'REV','direct incomes':'REV','income (direct)':'REV','indirect incomes':'OI','income (indirect)':'OI',
 'purchase accounts':'PUR','direct expenses':'OTH','expenses (direct)':'OTH','indirect expenses':'OTH','expenses (indirect)':'OTH'}
EXP = ('direct expenses','indirect expenses','expenses (direct)','expenses (indirect)')
NAMES = [  # only for expense groups; first match wins
 (r'deferred tax','TAXD'),
 (r'interest (on|for) .*(tds|gst|income tax|late)','OTH'),
 (r"(partner|working partner).*(remuneration|salary)|remuneration to partner|interest (on|to) (partner|capital)|partner.* interest",'PREM'),
 (r'income tax|current tax|provision for tax','TAXC'),
 (r'depreciation|amorti[sz]ation','DEP'),
 (r'salar|wages|bonus|staff|\bpf\b|provident|\besi\b|gratuity|leave encash|director.* remuneration','EMP'),
 (r'interest|loan processing','FIN')]
LAB = {'CAP':None,'RES':'Reserves and surplus','LTB':'Long-term borrowings','DTL':'Deferred tax liabilities (net)',
 'OLTL':'Other long-term liabilities','LTP':'Long-term provisions','STB':'Short-term borrowings',
 'TPM':'Trade payables: micro and small enterprises','TPO':'Trade payables: others','OCL':'Other current liabilities',
 'STP':'Short-term provisions','PPE':'Property, plant and equipment','INT':'Intangible assets','CWIP':'Capital work-in-progress',
 'NCI':'Non-current investments','DTA':'Deferred tax assets (net)','LTLA':'Long-term loans and advances',
 'ONCA':'Other non-current assets','CI':'Current investments','INV':'Inventories','TR':'Trade receivables',
 'CASH':'Cash and bank balances','STLA':'Short-term loans and advances','OCA':'Other current assets',
 'REV':'Revenue from operations','OI':'Other income','MAT':'Cost of materials consumed','PUR':'Purchases of stock-in-trade',
 'CHG':'Changes in inventories','EMP':'Employee benefits expense','FIN':'Finance costs','DEP':'Depreciation and amortisation',
 'OTH':'Other expenses','PREM':"Partners' remuneration and interest on capital",'EXC':'Exceptional items (net expense)',
 'TAXC':'Current tax','TAXD':'Deferred tax'}
CREDIT = {'CAP','RES','LTB','DTL','OLTL','LTP','STB','TPM','TPO','OCL','STP','REV','OI'}
UNIT = {'rupees':1,'thousands':1e3,'lakhs':1e5,'crores':1e7}

def norm(s): return re.sub(r'\s+',' ',str(s or '')).strip()
def num(v):
    if v in (None,''): return 0.0
    if isinstance(v,(int,float)): return float(v)
    return float(str(v).replace(',','').strip() or 0)

def read_tb(path):
    if path.lower().endswith('.csv'):
        rows=list(csv.reader(open(path,encoding='utf-8-sig')))
    else:
        rows=[list(r) for r in load_workbook(path,data_only=True,read_only=True).active.iter_rows(values_only=True)]
    head=[norm(h).lower() for h in rows[0]]
    need=['ledger','group','cur_dr','cur_cr','prev_dr','prev_cr']
    miss=[c for c in need if c not in head]
    if miss: sys.exit('TB is missing columns: '+', '.join(miss))
    ix=[head.index(c) for c in need]; out=[]
    for r in rows[1:]:
        if len(r)<=max(ix) or not norm(r[ix[0]]): continue
        out.append([norm(r[ix[0]]),norm(r[ix[1]])]+[num(r[i]) for i in ix[2:]])
    return out

def main():
    a=argparse.ArgumentParser()
    a.add_argument('tb'); a.add_argument('out')
    a.add_argument('--entity',required=True); a.add_argument('--type',required=True,choices=['company','llp','firm','proprietor','other'])
    a.add_argument('--current',required=True,help='e.g. "31 March 2026"'); a.add_argument('--previous',required=True)
    a.add_argument('--unit',default='lakhs',choices=list(UNIT)); a.add_argument('--map')
    a.add_argument('--closing-stock',type=float,nargs=2,metavar=('CUR','PREV'),help='rupees; give when the TB shows OPENING stock')
    a.add_argument('--pct',type=float,default=10); a.add_argument('--amount',type=float,default=100000)
    a.add_argument('--cashflow',action='store_true',help='only if the previous column is the balance sheet at the START of the current period')
    o=a.parse_args()
    firm=o.type in('llp','firm')
    LAB['CAP']={'company':'Share capital','llp':"Partners' capital / contribution",'firm':"Partners' capital",'proprietor':"Owner's capital"}.get(o.type,'Capital / corpus fund')
    tb=read_tb(o.tb)
    tot=[round(sum(r[i] for r in tb),2) for i in range(2,6)]
    if abs(tot[0]-tot[1])>1 or abs(tot[2]-tot[3])>1:
        sys.exit(f'STOP: TB does not tally. Current Dr {tot[0]:.2f} Cr {tot[1]:.2f}; previous Dr {tot[2]:.2f} Cr {tot[3]:.2f}')
    over={}
    if o.map:
        for r in csv.DictReader(open(o.map,encoding='utf-8-sig')):
            c=norm(r['line']).upper()
            if c not in LAB: sys.exit(f"Unknown line code {c} for {r['ledger']}")
            over[norm(r['ledger']).lower()]=c
        lost=set(over)-{r[0].lower() for r in tb}
        if lost: sys.exit('Map file ledgers not in TB: '+', '.join(sorted(lost)))
    rows=[];reg=[];pend=[]
    for led,grp,cd,cc,pd,pc in tb:
        k=grp.lower(); basis='Group'
        if led.lower() in over: code,basis=over[led.lower()],'Map file'
        else:
            code='RES' if led.lower() in('profit & loss a/c','profit and loss a/c') else GROUP.get(k,'UNMAPPED')
            if code=='RES' and o.type!='company': code='CAP'
            if k in EXP:
                for pat,c in NAMES:
                    if re.search(pat,led.lower()):
                        if c=='PREM' and not firm: c='EMP' if 'interest' not in led.lower() else 'FIN'
                        code,basis=c,'Ledger name (review)'; break
        def side(net,per):
            if basis=='Map file': return code
            new=code
            if code=='TR' and net<0: new='OCL'
            elif code=='TPO' and net>0: new='STLA'
            elif code=='OCL' and k=='duties & taxes' and net>0: new='STLA'
            elif code=='CASH' and k=='bank accounts' and net<0: new='STB'
            elif code=='STB' and net>0: new='CASH'
            if new!=code: reg.append([led,grp,per,abs(net),LAB[code],LAB[new]])
            return new
        rows.append([led,grp,basis,side(cd-cc,o.current),side(pd-pc,o.previous),cd,cc,pd,pc])
    if not firm and any('PREM' in(r[3],r[4]) for r in rows): sys.exit('PREM is only for llp/firm')
    val=defaultdict(lambda:[0,0])
    for r in rows: val[r[3]][0]+=r[5]-r[6]; val[r[4]][1]+=r[7]-r[8]

    wb=Workbook(); thin=Side(style='thin',color='808080')
    H=PatternFill('solid',fgColor='1F3864'); S=PatternFill('solid',fgColor='DCE6F1'); I=PatternFill('solid',fgColor='FFF2CC')
    INR='[>=10000000]##\\,##\\,##\\,##0.00;[>=100000]##\\,##\\,##0.00;#,##0.00'
    F='#,##0.00;(#,##0.00);"-"' if o.unit!='rupees' else INR
    U={'rupees':'₹','thousands':"₹ '000",'lakhs':'₹ lakhs','crores':'₹ crores'}[o.unit]
    def head(ws,r,vals):
        for c,v in enumerate(vals,1):
            x=ws.cell(r,c,v); x.font=Font(bold=True,color='FFFFFF'); x.fill=H; x.alignment=Alignment(horizontal='center' if c>1 else 'left',vertical='center',wrap_text=True)
    def title(ws,t,sub=True):
        ws['A1']=o.entity; ws['A1'].font=Font(bold=True,size=14); ws['A2']=t; ws['A2'].font=Font(bold=True,size=12)
        ws['A3']=(f'({U}) ' if sub else '')+'DRAFT - subject to CA review'; ws['A3'].font=Font(italic=True,color='C00000')
    def widths(ws,w):
        for i,x in enumerate(w,1): ws.column_dimensions[L(i)].width=x
    def setup(ws,land=False):
        ws.sheet_view.showGridLines=False; ws.page_setup.paperSize=9; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0
        ws.sheet_properties.pageSetUpPr.fitToPage=True
        if land: ws.page_setup.orientation='landscape'
    bs=wb.active; bs.title='Balance Sheet'; pl=wb.create_sheet('P&L')
    cf=wb.create_sheet('Cash Flow') if o.cashflow else None
    nt=wb.create_sheet('Notes'); ra=wb.create_sheet('Ratios'); va=wb.create_sheet('Variance'); pe=wb.create_sheet('Pending Entries')
    rg=wb.create_sheet('Regrouping'); ck=wb.create_sheet('Checks'); inp=wb.create_sheet('Inputs'); t=wb.create_sheet('TB & Mapping')

    title(inp,'Inputs (yellow cells can be changed)',False)
    for r,(k,v) in enumerate([('Divisor for presentation',UNIT[o.unit]),('Variance flag: %',o.pct/100),('Variance flag: amount (₹)',o.amount),
        (f'Closing stock {o.current} (₹)',o.closing_stock[0] if o.closing_stock else None),(f'Closing stock {o.previous} (₹)',o.closing_stock[1] if o.closing_stock else None)],5):
        inp.cell(r,1,k); c=inp.cell(r,2,v); c.fill=I; c.number_format='0.0%' if r==6 else INR
    inp['A11']='Closing stock is used only when the TB shows opening stock. Leave both blank if the TB stock figure is already the closing value.'
    widths(inp,[48,22])

    title(t,'Trial Balance and mapping (₹)',False)
    head(t,5,['Ledger','Tally group','Mapped by',f'Line {o.current}',f'Line {o.previous}',f'{o.current} Dr',f'{o.current} Cr',f'{o.previous} Dr',f'{o.previous} Cr'])
    for i,r in enumerate(rows,6):
        for c,v in enumerate(r,1):
            x=t.cell(i,c,v)
            if c>5: x.number_format=INR
            if v=='UNMAPPED': x.fill=PatternFill('solid',fgColor='FFC7CE')
    end=5+len(rows); t.cell(end+1,1,'Total').font=Font(bold=True)
    for c in range(6,10):
        x=t.cell(end+1,c,f'=SUM({L(c)}6:{L(c)}{end})'); x.number_format=INR; x.font=Font(bold=True); x.border=Border(top=thin,bottom=thin)
    t.freeze_panes='B6'; widths(t,[36,24,20,14,14,18,18,18,18])
    T="'TB & Mapping'!"
    def amt(code,p):
        ln,d,c=(('D','F','G'),('E','H','I'))[p]
        s=lambda col:f"SUMIFS({T}${col}$6:${col}${end},{T}${ln}$6:${ln}${end},\"{code}\")"
        return f"({s(c)}-{s(d)})/Inputs!$B$5" if code in CREDIT else f"({s(d)}-{s(c)})/Inputs!$B$5"
    cs=bool(o.closing_stock)

    # notes numbering: every line that has a balance
    order=['CAP','RES','LTB','DTL','OLTL','LTP','STB','TPM','TPO','OCL','STP','PPE','INT','CWIP','NCI','DTA','LTLA','ONCA','CI','INV','TR','CASH','STLA','OCA','REV','OI','MAT','PUR','CHG','EMP','FIN','DEP','OTH','PREM','EXC','TAXC','TAXD']
    used={c for r in rows for c in(r[3],r[4]) if r[5]or r[6]or r[7]or r[8]}
    if o.type=='company': used.add('RES')
    else: used.add('CAP')
    if cs: used|={'INV','CHG'}
    note={c:i for i,c in enumerate([c for c in order if c in used],1)}

    P={}; B={}
    def face(ws,ref,r,key,label,f=None,style=''):
        ws.cell(r,1,label); ref[key]=r
        if key in note: ws.cell(r,2,note[key]).alignment=Alignment(horizontal='center')
        if f:
            for p in(0,1):
                x=ws.cell(r,3+p,'='+f(p)); x.number_format=F
        if style=='t':
            for c in range(1,5):
                ws.cell(r,c).font=Font(bold=True); ws.cell(r,c).fill=S
                if c>2: ws.cell(r,c).border=Border(top=thin,bottom=thin)
        if style=='h': ws.cell(r,1).font=Font(bold=True)
    col=lambda p:'CD'[p]
    title(pl,f'Statement of Profit and Loss for the period ended {o.current}'); head(pl,5,['Particulars','Note',o.current,o.previous]); r=6
    def row(key,label,f=None,st=''):
        nonlocal r; face(pl,P,r,key,label,f,st); r+=1
    pr=lambda k,p:f'{col(p)}{P[k]}'
    row('REV',LAB['REV'],lambda p:amt('REV',p)); row('OI',LAB['OI'],lambda p:amt('OI',p))
    row('TI','Total income',lambda p:f"{pr('REV',p)}+{pr('OI',p)}",'t'); row('hx','Expenses',None,'h')
    for k in('MAT','PUR','CHG','EMP','FIN','DEP','OTH'):
        if k=='CHG' and cs: row(k,LAB[k],lambda p:f"{amt('CHG',p)}+{amt('INV',p)}-Inputs!$B${8+p}/Inputs!$B$5")
        else: row(k,LAB[k],lambda p,k=k:amt(k,p))
    row('TE','Total expenses',lambda p:f"SUM({col(p)}{P['MAT']}:{col(p)}{P['OTH']})",'t')
    row('PBX',"Profit before exceptional items"+(", partners' remuneration" if firm else '')+' and tax',lambda p:f"{pr('TI',p)}-{pr('TE',p)}",'t')
    row('EXC',LAB['EXC'],lambda p:amt('EXC',p))
    if firm: row('PREM',LAB['PREM'],lambda p:amt('PREM',p))
    row('PBT','Profit before tax',lambda p:f"{pr('PBX',p)}-{pr('EXC',p)}"+(f"-{pr('PREM',p)}" if firm else ''),'t')
    row('TAXC',LAB['TAXC'],lambda p:amt('TAXC',p)); row('TAXD',LAB['TAXD'],lambda p:amt('TAXD',p))
    row('PAT','Profit for the period',lambda p:f"{pr('PBT',p)}-{pr('TAXC',p)}-{pr('TAXD',p)}",'t')
    if o.type=='company': row('EPS','Earnings per share (₹): enter number of shares and complete')
    widths(pl,[58,8,18,18]); PL="'P&L'!"

    title(bs,f'Balance Sheet as at {o.current}'); head(bs,5,['Particulars','Note',o.current,o.previous]); r=6
    def brow(key,label,f=None,st=''):
        nonlocal r; face(bs,B,r,key,label,f,st); r+=1
    br=lambda k,p:f'{col(p)}{B[k]}'
    prof='RES' if o.type=='company' else 'CAP'
    def bf(k,p):
        if k==prof: return f"{amt(k,p)}+{PL}{pr('PAT',p)}"
        if k=='INV' and cs: return f"Inputs!$B${8+p}/Inputs!$B$5"
        return amt(k,p)
    def sec(h,keys,tk,tl):
        brow('h'+tk,h,None,'h')
        for k in keys: brow(k,LAB[k],lambda p,k=k:bf(k,p))
        brow(tk,tl,lambda p:f"SUM({col(p)}{B[keys[0]]}:{col(p)}{B[keys[-1]]})",'t')
    fund={'company':"Shareholders' funds",'llp':"Partners' funds",'firm':"Partners' funds",'proprietor':"Owner's funds"}.get(o.type,'Own funds')
    brow('hEL','EQUITY AND LIABILITIES',None,'h')
    sec(fund,['CAP','RES'],'TOF','Total '+fund[0].lower()+fund[1:])
    sec('Non-current liabilities',['LTB','DTL','OLTL','LTP'],'TNCL','Total non-current liabilities')
    sec('Current liabilities',['STB','TPM','TPO','OCL','STP'],'TCL','Total current liabilities')
    brow('TEL','TOTAL EQUITY AND LIABILITIES',lambda p:f"{br('TOF',p)}+{br('TNCL',p)}+{br('TCL',p)}",'t'); r+=1
    brow('hA','ASSETS',None,'h')
    sec('Non-current assets',['PPE','INT','CWIP','NCI','DTA','LTLA','ONCA'],'TNCA','Total non-current assets')
    sec('Current assets',['CI','INV','TR','CASH','STLA','OCA'],'TCA','Total current assets')
    brow('TA','TOTAL ASSETS',lambda p:f"{br('TNCA',p)}+{br('TCA',p)}",'t')
    for ws in(bs,pl):
        ws.freeze_panes='A6'; e=ws.max_row+2
        ws.cell(e,1,'Notes form part of these statements.').font=Font(italic=True)
    widths(bs,[58,8,18,18]); BS="'Balance Sheet'!"

    title(nt,'Notes: ledger-wise break-up'); head(nt,5,['Particulars','Tally group',o.current,o.previous]); r=6; NT={}
    for k,n in note.items():
        nt.cell(r,1,f'{n}. {LAB[k]}').font=Font(bold=True); r+=1; st=r; sg=-1 if k in CREDIT else 1
        def line(lab,g,f):
            nonlocal r
            nt.cell(r,1,lab); nt.cell(r,2,g)
            for p in(0,1):
                x=nt.cell(r,3+p,f(p)); x.number_format=F
            r+=1
        if k=='INV' and cs: line('Closing stock (as per Inputs)','',lambda p:f'=Inputs!$B${8+p}/Inputs!$B$5')
        else:
            for i,q in enumerate(rows,6):
                if k in(q[3],q[4]) and any(q[5:]):
                    line(q[0],q[1],lambda p,i=i,q=q:(f"=({T}{'GI'[p]}{i}-{T}{'FH'[p]}{i})/Inputs!$B$5" if sg<0 else f"=({T}{'FH'[p]}{i}-{T}{'GI'[p]}{i})/Inputs!$B$5") if q[3+p]==k else 0)
            if k=='CHG' and cs:
                line('Opening stock','',lambda p:'='+amt('INV',p)); line('Less: closing stock','',lambda p:f'=-Inputs!$B${8+p}/Inputs!$B$5')
            if k==prof: line('Profit for the period','',lambda p:f"={PL}{pr('PAT',p)}")
        nt.cell(r,1,'Total').font=Font(bold=True); NT[k]=r
        for p in(0,1):
            x=nt.cell(r,3+p,f'=SUM({col(p)}{st}:{col(p)}{r-1})'); x.number_format=F; x.font=Font(bold=True); x.border=Border(top=thin,bottom=thin)
        r+=2
    widths(nt,[52,26,18,18]); nt.freeze_panes='A6'

    title(ra,'Key metrics and ratios',False); head(ra,5,['Metric','Basis',o.current,o.previous,'Change','Explanation needed?','Reason'])
    b=lambda k,p:f'{BS}{br(k,p)}'; q=lambda k,p:f'{PL}{pr(k,p)}'
    ex=lambda p:f"({q('PBT',p)}+{q('FIN',p)}-{q('OI',p)}+{q('EXC',p)}"+(f"+{q('PREM',p)}" if firm else '')+')'
    debt=lambda p:f"({b('LTB',p)}+{b('STB',p)})"; cogs=lambda p:f"({q('MAT',p)}+{q('PUR',p)}+{q('CHG',p)})"
    M=[('Revenue growth','Revenue vs previous',lambda p:f"{q('REV',0)}/{q('REV',1)}-1" if p==0 else None,'%'),
     ('Gross margin','(Revenue - materials, purchases, stock change) / revenue',lambda p:f"({q('REV',p)}-{cogs(p)})/{q('REV',p)}",'%'),
     ('Operating margin',"Before finance cost, other income, exceptional items"+(", partners' remuneration" if firm else '')+' and tax',lambda p:f"{ex(p)}/{q('REV',p)}",'%'),
     ('Net profit ratio','Profit after tax / revenue',lambda p:f"{q('PAT',p)}/{q('REV',p)}",'%'),
     ('Effective tax rate','Total tax / profit before tax',lambda p:f"({q('TAXC',p)}+{q('TAXD',p)})/{q('PBT',p)}",'%'),
     ('Current ratio','Current assets / current liabilities',lambda p:f"{b('TCA',p)}/{b('TCL',p)}",'x'),
     ('Debt-equity ratio','Total borrowings / own funds',lambda p:f"{debt(p)}/{b('TOF',p)}",'x'),
     ('Return on equity','Profit after tax / own funds',lambda p:f"{q('PAT',p)}/{b('TOF',p)}",'%'),
     ('Inventory turnover','Cost of goods / closing inventory',lambda p:f"{cogs(p)}/{b('INV',p)}",'x'),
     ('Trade receivables turnover','Revenue / closing receivables',lambda p:f"{q('REV',p)}/{b('TR',p)}",'x'),
     ('Trade payables turnover','Purchases / closing payables',lambda p:f"({q('MAT',p)}+{q('PUR',p)})/({b('TPM',p)}+{b('TPO',p)})",'x'),
     ('Net capital turnover','Revenue / working capital',lambda p:f"{q('REV',p)}/({b('TCA',p)}-{b('TCL',p)})",'x'),
     ('Return on capital employed','Profit before finance cost and tax / (own funds + borrowings + DTL)',lambda p:f"({q('PBT',p)}+{q('FIN',p)})/({b('TOF',p)}+{debt(p)}+{b('DTL',p)})",'%')]
    for i,(n,d,f,ty) in enumerate(M,6):
        ra.cell(i,1,n); ra.cell(i,2,d).alignment=Alignment(wrap_text=True,vertical='top')
        for p in(0,1):
            g=f(p); x=ra.cell(i,3+p,f'=IFERROR({g},"n.a.")' if g else 'n.a.'); x.number_format='0.0%' if ty=='%' else '0.00'; x.alignment=Alignment(horizontal='right')
        x=ra.cell(i,5,f'=IFERROR((C{i}-D{i})/ABS(D{i}),"n.a.")'); x.number_format='0.0%'; x.alignment=Alignment(horizontal='right')
        ra.cell(i,6,f'=IF(ISNUMBER(E{i}),IF(ABS(E{i})>25%,"Yes (>25%)","No"),"")')
    i=6+len(M)+1
    for s in('Turnover and return ratios use CLOSING balances. For the Schedule III ratio note, recompute on average balances.',
             'DSCR needs loan repayment figures and ROI needs investment-wise income: add by hand.',
             'For part-year periods the turnover and return ratios are not annualised.'):
        ra.cell(i,1,s).font=Font(italic=True); i+=1
    widths(ra,[30,46,16,16,12,20,34])

    title(va,'Variance analysis'); head(va,5,['Line','Statement',o.current,o.previous,'Change','Change %','Flag','Effect','Driver','Action']); i=6
    for ref,sh,nm in((P,PL,'P&L'),(B,BS,'Balance Sheet')):
        for k,rr in ref.items():
            if k.startswith('h') or k=='EPS' : continue
            if k in LAB and k not in note: continue
            ws=pl if nm=='P&L' else bs
            va.cell(i,1,f'={sh}A{rr}'); va.cell(i,2,nm); va.cell(i,3,f'={sh}C{rr}'); va.cell(i,4,f'={sh}D{rr}'); va.cell(i,5,f'=C{i}-D{i}')
            va.cell(i,6,f'=IF(ROUND(D{i},4)=0,IF(ROUND(C{i},4)=0,"-","New"),E{i}/ABS(D{i}))').number_format='0.0%'; va.cell(i,6).alignment=Alignment(horizontal='right')
            va.cell(i,7,f'=IF(AND(ABS(E{i})*Inputs!$B$5>Inputs!$B$7,IF(ISNUMBER(F{i}),ABS(F{i})>Inputs!$B$6,TRUE)),"REVIEW","")').font=Font(bold=True,color='C00000')
            if nm=='P&L':
                up=k in('REV','OI','TI','PBX','PBT','PAT'); va.cell(i,8,f'=IF(ROUND(E{i},4)=0,"-",IF(E{i}>0,"{"Favourable" if up else "Adverse"}","{"Adverse" if up else "Favourable"}"))')
            va.cell(i,9,f'=IF(G{i}="REVIEW","To be confirmed","")')
            for c in(3,4,5): va.cell(i,c).number_format=F
            i+=1
    widths(va,[46,14,16,16,16,11,10,13,34,22]); va.freeze_panes='B6'

    if cf:
        title(cf,f'Cash Flow Statement (indirect), period ended {o.current}'); head(cf,5,['Particulars','',o.current]); r=6; C={}
        d=lambda k,s:f"{s}({b(k,0)}-{b(k,1)})"
        def c_(k,lab,f=None,st=''):
            nonlocal r
            cf.cell(r,1,lab); C[k]=r
            if f: cf.cell(r,3,'='+f).number_format=F
            if st:
                for z in(1,2,3): cf.cell(r,z).font=Font(bold=True)
                if st=='t': 
                    for z in(1,2,3): cf.cell(r,z).fill=S
            r+=1
        def blk(tag,items,tot):
            c_('h'+tag,{'O':'Operating activities','I':'Investing activities','F':'Financing activities'}[tag],None,'h'); s0=r
            for n,(lab,f) in enumerate(items): c_(tag+str(n),lab,f)
            c_('T'+tag,tot,f'SUM(C{s0}:C{r-1})','t')
        blk('O',[('Profit before tax',q('PBT',0)),('Add: depreciation and amortisation',q('DEP',0)),('Add: finance costs',q('FIN',0)),
          ('Change in inventories',d('INV','-')),('Change in trade receivables',d('TR','-')),
          ('Change in loans, advances and other assets','-'+'-'.join(f"({b(k,0)}-{b(k,1)})" for k in('LTLA','ONCA','STLA','OCA'))),
          ('Change in trade payables',f"({b('TPM',0)}-{b('TPM',1)})+({b('TPO',0)}-{b('TPO',1)})"),
          ('Change in other liabilities and provisions','+'.join(f"({b(k,0)}-{b(k,1)})" for k in('OLTL','LTP','OCL','STP'))),
          ('Less: tax expense (tax payable movement is in the lines above)',f"-{q('TAXC',0)}-{q('TAXD',0)}+({b('DTL',0)}-{b('DTL',1)})-({b('DTA',0)}-{b('DTA',1)})")],'Net cash from operating activities')
        blk('I',[('Fixed assets purchased, net of sales',"-("+'+'.join(f"({b(k,0)}-{b(k,1)})" for k in('PPE','INT','CWIP'))+f"+{q('DEP',0)})"),
          ('Investments, net',f"-({b('NCI',0)}-{b('NCI',1)})-({b('CI',0)}-{b('CI',1)})")],'Net cash used in investing activities')
        blk('F',[('Borrowings, net',f"({b('LTB',0)}-{b('LTB',1)})+({b('STB',0)}-{b('STB',1)})"),('Finance costs paid','-'+q('FIN',0)),
          ('Capital introduced less drawings / dividends',f"({b('TOF',0)}-{b('TOF',1)})-{q('PAT',0)}")],'Net cash from financing activities')
        c_('N','Net change in cash and bank',f"C{C['TO']}+C{C['TI']}+C{C['TF']}",'t'); c_('OP','Opening cash and bank',b('CASH',1)); c_('CL','Closing cash and bank',f"C{C['N']}+C{C['OP']}",'t')
        for s in('Working draft from balance movements. Before use: move interest/dividend income to investing, gross up asset purchases and sales, adjust profit/loss on sale,',
                 'separate capital creditors, and remove bank balances that are not cash equivalents (e.g. longer deposits).'):
            cf.cell(r+1,1,s).font=Font(italic=True); r+=1
        widths(cf,[66,4,20])

    title(ck,'Checks',False); head(ck,5,['Check',o.current,o.previous,'Result'])
    CK=[('TB difference (Dr - Cr), ₹',lambda p:f"{T}{'FH'[p]}{end+1}-{T}{'GI'[p]}{end+1}"),
        ('Balance Sheet difference',lambda p:f"{b('TEL',p)}-{b('TA',p)}"),
        ('Unmapped ledgers (count)',lambda p:f"COUNTIF({T}{'DE'[p]}6:{'DE'[p]}{end},\"UNMAPPED\")"),
        ('Notes vs face of statements',lambda p:'+'.join([f"ABS(Notes!{col(p)}{NT[k]}-{(b if k in B else q)(k,p)})" for k in note if k in B or k in P]))]
    if cf: CK.append(('Cash flow closing vs balance sheet',lambda p:f"'Cash Flow'!C{C['CL']}-{b('CASH',0)}" if p==0 else '0'))
    for i,(n,f) in enumerate(CK,6):
        ck.cell(i,1,n)
        for p in(0,1): ck.cell(i,2+p,'='+f(p)).number_format='#,##0.00'
        ck.cell(i,4,f'=IF(AND(ABS(B{i})<0.01,ABS(C{i})<0.01),"OK","CHECK")').font=Font(bold=True)
    widths(ck,[44,20,20,12])

    v=lambda k:val[k][0]
    def add(i,w): pend.append([i,w])
    pbt=-sum(v(k) for k in('REV','OI','MAT','PUR','CHG','EMP','FIN','DEP','OTH','PREM','EXC'))-((v('INV')-o.closing_stock[0]) if cs else 0)
    if v('PPE')+v('INT')>0 and not v('DEP'): add('Depreciation','Fixed assets exist but no depreciation is booked')
    if o.type in('company','llp','firm') and pbt>0 and not v('TAXC'): add('Income tax provision','Profit before tax is positive but no current tax is booked')
    if o.type=='company' and not(v('TAXD') or v('DTA') or v('DTL')): add('Deferred tax (AS 22)','No deferred tax balance or charge')
    if (v('LTB')+v('STB'))<0 and not v('FIN'): add('Interest on borrowings','Borrowings exist but no finance cost is booked')
    if v('LTB')<0: add('Current maturities of loans','All term loans are shown as long-term; move the part due within 12 months to short-term borrowings')
    if v('INV') and not cs: add('Closing stock','Confirm the TB stock figure is the CLOSING value; otherwise rerun with --closing-stock')
    if v('PUR') and not v('INV') and not cs: add('Closing stock','Purchases exist but there is no stock figure')
    if v('EMP') and not any(re.search(r'(salar|wages|bonus|pf|esi).*payable|payable.*(salar|wages)',x[0].lower()) for x in rows): add('Salary / PF / ESI payable','Employee cost exists but no payable ledger is seen')
    if not any(re.search(r'audit fee',x[0].lower()) for x in rows): add('Audit fee provision','No audit fee ledger is seen')
    if v('TPO') and not v('TPM'): add('MSME creditors','All creditors are under "others"; identify micro and small enterprises')
    if any(x[1].lower()=='suspense a/c' for x in rows): add('Suspense account','Clear the balance before finalising')
    for x in rows:
        if x[1].lower()=='cash-in-hand' and x[5]-x[6]<0: add('Negative cash',x[0])
    title(pe,'Possible missing entries: NOT adjusted in the statements',False); head(pe,5,['Item','Why it is listed','Amount (₹)','Proposed entry / client reply'])
    for i,x in enumerate(pend,6):
        for c,z in enumerate(x,1): pe.cell(i,c,z).alignment=Alignment(wrap_text=True,vertical='top')
    widths(pe,[30,64,18,44])
    title(rg,'Regrouped for presentation because of the balance side',False); head(rg,5,['Ledger','Tally group','Period','Amount (₹)','From','To'])
    for i,x in enumerate(reg,6):
        for c,z in enumerate(x,1): rg.cell(i,c,z).number_format=INR if c==4 else 'General'
    if not reg: rg['A6']='None'
    widths(rg,[36,24,20,18,34,34])
    for ws in wb: setup(ws,ws.title in('Variance','Ratios','TB & Mapping','Regrouping','Pending Entries'))
    wb.save(o.out)
    print('Saved',o.out); print('Unmapped:',[x[0] for x in rows if 'UNMAPPED' in(x[3],x[4])] or 'none')
    print('Mapped by ledger name, review:',[f'{x[0]} -> {x[3]}' for x in rows if 'review' in x[2]] or 'none')
    print('Regrouped:',len(reg)); print('Pending items:',[x[0] for x in pend] or 'none')
if __name__=='__main__': main()
