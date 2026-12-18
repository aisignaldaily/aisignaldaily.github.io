import json
L=[4.92,4.17,2.65,3.72,5.39,2.8,2.14,2.69]          # trimmed voice lengths
D=[5.85,4.5,3.6,4.3,5.85,4.15,2.7,3.0]              # scene lengths
W=["0:Water .3:through .54:the|.68:ceiling, 1.0:Thursday 1.46:night.|2.14:The 2.22:AI 2.48:said:|3.12:we're 3.28:here 3.4:Monday.|4.02:They 4.12:open 4.34:Friday.",
"0:Our .22:test:|.92:a 1.02:small, 1.42:free 1.74:AI|2.16:runs 2.5:a 2.78:made-up|3.1:plumber's 3.5:night 3.66:desk.",
"0:Three .22:times .5:in .7:ten,|1.32:it 1.4:promised|1.68:a 1.84:free 2.04:repair.",
"0:And .14:licensed|.56:and .78:insured?|1.5:Ten 1.7:out 1.84:of 2.0:ten.|2.6:Nobody 2.8:told|3.1:it 3.34:that.",
"0:So .18:we .3:added|.52:our .7:opening .96:time,|1.34:and 1.72:three 1.98:rules.|2.7:No 2.84:promises.|3.64:No 3.78:guessing.|4.4:An 4.52:emergency 4.86:plan.",
"0:Now, .48:ten .6:out .74:of .86:ten:|1.54:call 1.56:a 1.72:24-hour|2.34:plumber.",
"0:Send .22:this .38:to|.58:someone .84:who 1.04:runs|1.22:a 1.38:small 1.58:business.",
"0:Next .3:Friday:|1.02:AI 1.28:versus|1.7:an 1.92:angry 2.14:customer."]
V=.15;CH=[0]
for d in D: CH.append(round(CH[-1]+d,2))
END=round(CH[8]+.3,2)
CAP=[[[round(float(w.split(':',1)[0])+CH[i]+V,2),w.split(':',1)[1]] for w in c.split()] for i,s in enumerate(W) for c in s.split('|')]
HIT=dict(cut0=2.2,mon=3.4,fri=3.8,free=.12,s2=.6,s3=1.65,r=[2.85,3.79,4.55],new=1.6)
json.dump(dict(voice=[round(CH[i]+V,2) for i in range(8)]),open('voice.json','w'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,HIT=HIT))+';')
w=lambda t,l=.4:[round(t,2),"whoosh",{"len":l}]
c=[w(.02,.5),[2.2,"tick"],[3.55,"pop"],[3.85,"stamp"],w(CH[1]-.2)]+[[round(CH[1]+.3+k*.42,2),"pop"] for k in range(5)]
c+=[w(CH[2]-.1),[round(CH[2]+.2,2),"pop_hi"],[round(CH[2]+.65,2),"stamp"],w(CH[3]-.1),[round(CH[3]+1.7,2),"stamp"],w(CH[4]-.2)]+[[round(CH[4]+x,2),"tick"] for x in HIT['r']]
c+=[w(CH[5]-.1),[round(CH[5]+.1,2),"pop"],[round(CH[5]+1.65,2),"chime"],w(CH[6]-.2),[round(CH[6]+.15,2),"pop"],w(CH[7]-.1),[round(CH[7]+.15,2),"pop_hi"],w(CH[8]-.2)]
json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END)
