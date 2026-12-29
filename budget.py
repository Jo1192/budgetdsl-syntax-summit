"""BudgetDSL: a tiny declarative language for monthly budgets.
Grammar:
  income <name> <amount>
  expense <name> <amount> [category]
  goal <name> <amount>
  print summary|goals|expenses
Amounts accept k suffix (500k = 500000). Comments start with #.
"""
import sys, re
def amount(tok):
    tok=tok.replace("_","").replace(",","")
    mult=1
    if tok.lower().endswith("k"): mult=1000; tok=tok[:-1]
    return float(tok)*mult
def run(src):
    income={}; expenses={}; goals={}; out=[]
    for lineno,raw in enumerate(src.splitlines(),1):
        line=raw.split("#")[0].strip()
        if not line: continue
        p=line.split()
        cmd=p[0].lower()
        try:
            if cmd=="income": income[p[1]]=amount(p[2])
            elif cmd=="expense": expenses[p[1]]=(amount(p[2]), p[3] if len(p)>3 else "general")
            elif cmd=="goal": goals[p[1]]=amount(p[2])
            elif cmd=="print" and p[1]=="summary":
                ti=sum(income.values()); te=sum(v for v,_ in expenses.values())
                out += [f"Income: {ti:,.0f}", f"Expenses: {te:,.0f}", f"Remaining: {ti-te:,.0f}",
                        f"Savings rate: {(ti-te)/ti*100:.1f}%" if ti else "Savings rate: n/a"]
            elif cmd=="print" and p[1]=="expenses":
                for n,(v,c) in sorted(expenses.items(), key=lambda x:-x[1][0]):
                    out.append(f"{n} [{c}]: {v:,.0f}")
            elif cmd=="print" and p[1]=="goals":
                ti=sum(income.values()); te=sum(v for v,_ in expenses.values()); rem=ti-te
                for n,g in goals.items():
                    months=g/rem if rem>0 else float("inf")
                    out.append(f"Goal {n}: {g:,.0f} -> {months:.1f} months at current surplus")
            else: raise ValueError(f"unknown statement: {line}")
        except Exception as e:
            raise SyntaxError(f"line {lineno}: {e}") from None
    return "\n".join(out)
if __name__=="__main__":
    src=open(sys.argv[1]).read() if len(sys.argv)>1 else sys.stdin.read()
    print(run(src))
