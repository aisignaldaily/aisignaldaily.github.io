import json
W={1:"0:This .12:couch .38:blocks .7:the .98:door.|1.58:Check 1.7:yours|2:before 2.34:you 2.5:buy 2.7:it.",
2:"0:We .1:typed .24:a .44:floor .64:plan.|1.3:Claude 1.46:built 1.76:it|1.98:in 2.12:3D,|2.9:then 3.04:tried|3.26:every 3.58:wall.",
3:"0:Balcony?|.7:Blocked.",33:".02:Kitchen?|.7:Blocked.",
4:"0:Under .16:the .26:window?|.94:It 1.05:fits.|1.65:One 1.9:wall|2.16:out 2.36:of 2.5:four.",
5:"0:And .12:you .2:can|.3:walk .52:around .82:inside.",
6:"0:Save .26:the .46:prompt|.66:in .88:the .98:caption.|1.74:Send 1.86:it 2.04:to|2.18:a 2.28:friend|2.52:buying 2.88:a 3.12:couch."}
AT={1:.25,2:3.65,3:7.85,33:10.2,4:12.35,5:16.1,6:18.25}
CAP=[[[round(float(w.split(':',1)[0])+AT[k],2),w.split(':',1)[1]] for w in c.split()] for k in AT for c in W[k].split('|')]
CH=[0,3.55,7.8,10.1,12.25,15.9,18.1,22.4,24.95]
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=25.3,hit=.5,one=1.05,CH=CH,CAP=CAP))+';')
H=lambda k:round(CH[k]+.5,2)
cues=[[.02,"stamp"],[.5,"tick"],[1.2,"tick"],[1.9,"tick"],[3.35,"whoosh",{"len":.5}],[3.9,"pop"],[4.35,"whoosh",{"len":.9}],[7.65,"whoosh",{"len":.4}],[8.22,"stamp"],[8.45,"pop"],[9.95,"whoosh",{"len":.4}],[10.52,"stamp"],[12.1,"whoosh",{"len":.4}],[12.67,"stamp"],[13.3,"chime"],[15.7,"whoosh",{"len":.5}],[16.5,"tick"],[17.1,"tick"],[17.7,"tick"],[18.0,"whoosh",{"len":.4}],[19.62,"pop"],[22.3,"whoosh",{"len":.4}],[22.52,"pop_hi"],[23.1,"tick"],[23.6,"tick"],[24.1,"tick"],[24.75,"whoosh",{"len":.4}],[24.97,"stamp"]]
json.dump({"dur":25.3,"bed":"air","bed_db":-24,"cues":cues},open('sound.json','w'))
