import json
W=[(.2,"0:Draw .2:your|.4:childhood .68:home,|1.1:and 1.4:walk|1.68:back 1.9:in."),
(3.0,"0:We .08:sketched|.46:a .56:made-up .84:one.|1.34:Claude 1.52:got|1.8:the 1.94:picture|2.22:and 2.6:one 2.78:prompt."),
(6.5,"0:Piano? .6:There."),(8.3,".02:Bunk .44:beds? 1.1:There."),(10.35,".02:Even .52:the|.64:tire .82:swing."),
(12.3,"0:We .1:checked|.28:16 .72:details.|1.7:All 1.86:16|2.3:were 2.56:there."),
(15.95,"0:But .12:we .26:never|.46:drew .78:this 1.0:teddy."),(18.15,"0:Or .36:the .46:flowers.|1.2:AI 1.4:added 1.9:them."),
(20.8,"0:Send .18:this .4:to|.56:someone .76:who|1.02:grew 1.14:up 1.3:there|1.48:with 1.66:you.")]
CAP=[[[round(float(w.split(':',1)[0])+a,2),w.split(':',1)[1]] for w in c.split()] for a,s in W for c in s.split('|')]
CH=[0,1.5,2.95,6.4,8.2,10.2,12.1,15.8,15.8,18.05,20.6,26.5]
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=26.9,sc=1.75,CH=CH,CAP=CAP))+';')
w=lambda t,l=.4:[t,"whoosh",{"len":l}]
cues=[w(.1,1.2),w(1.3),w(2.8),[3.1,"pop"],w(6.25),[6.8,"pop_hi"],w(8.05),[8.6,"pop_hi"],w(10.05),[10.6,"pop_hi"],w(11.9,.5)]+[[round(12.3+i*.085,2),"tick"] for i in range(0,16,2)]+[[13.87,"stamp"],w(15.65),[16.15,"tick"],[16.95,"stamp"],w(17.9),[18.45,"tick"],w(20.4,.6),[20.97,"pop"],[23.3,"pop_hi"],w(26.3)]
json.dump({"dur":26.9,"bed":"night","bed_db":-25,"cues":cues},open('sound.json','w'))
