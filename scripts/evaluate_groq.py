from genai.chatbot import ask_groq
from storage.db import read_from_db
import re

def parse_number(text):
    m = re.search(r"\$?\s*([0-9,]+(?:\.[0-9]+)?)", text.replace('\n',' '))
    if not m:
        return None
    s = m.group(1).replace(',', '')
    try:
        return float(s)
    except Exception:
        return None


df = read_from_db('sales_data')
truths = {}
truths['total_revenue'] = round(df['revenue'].sum(), 2)
truths['avg_order'] = round(df['revenue'].mean(), 2)

if 'customer_state' in df.columns and not df['customer_state'].dropna().empty:
    top_state = df.groupby('customer_state')['revenue'].sum().idxmax()
    truths['top_state'] = str(top_state)
else:
    truths['top_state'] = None

questions = [
    ('total_revenue', 'What is the total revenue?'),
    ('avg_order', 'What is the average order value?'),
    ('top_state', 'Which state has the highest revenue?')
]

results = []
for key, q in questions:
    print('Question:', q)
    resp = ask_groq(q)
    print('Response:', resp)
    if key in ('total_revenue', 'avg_order'):
        pred = parse_number(resp)
        truth = truths[key]
        ok = False
        if pred is None:
            ok = False
        elif truth == 0:
            ok = abs(pred - truth) < 1e-6
        else:
            ok = abs(pred - truth) / (abs(truth) if truth!=0 else 1) <= 0.05
        results.append((key, truth, pred, ok))
    else:
        truth = truths[key]
        if truth is None:
            results.append((key, truth, resp, None))
        else:
            # try to find a two-letter token or the truth string in response
            tokens = re.findall(r"[A-Za-z]{1,20}", resp)
            pred = None
            for t in tokens:
                if t.upper() == str(truth).upper():
                    pred = str(truth)
                    break
            ok = (pred is not None)
            results.append((key, truth, resp if pred is None else pred, ok))
    print('---')

# Summary
pass_count = sum(1 for r in results if r[3] is True)
total_evals = sum(1 for r in results if r[3] is not None)
print('\nEvaluation Results:')
for r in results:
    print(r)
print(f'Passed {pass_count}/{total_evals} => Accuracy: {pass_count/total_evals*100 if total_evals else 0:.1f}%')
