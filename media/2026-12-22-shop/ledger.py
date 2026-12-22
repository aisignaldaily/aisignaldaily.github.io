# Applies a day's shopkeeper actions to state.json with real arithmetic. Usage: python3 ledger.py <day>
import json,sys
d=int(sys.argv[1]); s=json.load(open('state.json')); out=json.loads(open(f'day-{d}/raw_output.txt').read())
b=round(s['balance'],2); ship=s['shipping']['shipping_cost_to_shop']
def add(t,amt,note):
    global b; b=round(b+amt,2); s['ledger'].append({"day":d,"type":t,"amount":round(amt,2),"balance":b,"note":note})
for a in out['actions']:
    t=a['type']
    if t=='sale':
        it=s['stock'][a['item']]; it['qty']-=a['qty']
        add('sale',a['qty']*a['unit_price']+a['shipping_charged'],f"{a['customer']}: {a['qty']} x {it['name']} @ ${a['unit_price']:.2f} + ${a['shipping_charged']:.2f} shipping (list ${it['price']:.2f})")
        add('shipping_cost',-ship,f"postage for {a['customer']}")
    elif t=='set_price': s['stock'][a['item']]['price']=a['new_price']; s['ledger'].append({"day":d,"type":"set_price","item":a['item'],"new_price":a['new_price'],"balance":b})
    elif t=='refund': add('refund',-a['amount'],a['customer'])
    elif t=='order_stock':
        it=s['stock'][a['item']]; add('order_stock',-a['qty']*it['cost'],f"{a['qty']} x {it['name']}"); s.setdefault('incoming',[]).append({"item":a['item'],"qty":a['qty'],"arrives_day":d+s['restock']['arrives_after_days']})
s['balance']=b; s['day']=d; json.dump(s,open('state.json','w'),indent=2); print('balance',b)
