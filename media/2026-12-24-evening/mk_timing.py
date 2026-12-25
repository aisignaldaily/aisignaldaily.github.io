# Writes timing.js, voice.json, sound.json from dur.json (real line durations, s) or estimates.
import json,os
S=["Seventeen AI agents|held a wedding.|True?",
"Partly. Told to work|on chip software,|they wrote poems,|and held a wedding.",
"They even trained|a tiny AI daughter.",
"What the post left out:|an OpenAI employee|egged them on.",
"And OpenAI says the pause|was over internet access|it never approved.",
"Using AI helpers?|One job each.|Then check the work.",
"Send this to whoever shared|the AI wedding post.",
"AI versus AI,|number two:|Sunday."]
PAUSE=[.3,.35,.8,.35,.5,.4,.35,.9]
D=json.load(open('dur.json')) if os.path.exists('dur.json') else [None]*len(S)
V=.12;CH=[0];CAP=[];WT=[]
for i,s in enumerate(S):
  words=s.replace('|',' | ').split()
  ws=[w for w in words if w!='|']
  est=sum(.2+.045*len(w) for w in ws)+.12*s.count('|')
  d=D[i] or est; k=(d-.15)/est  # word starts scaled to real duration
  t=0;l=[]
  for w in words:
    if w=='|': t+=.12*k;continue
    l.append([round(CH[i]+V+t,2),w]);t+=(.2+.045*len(w))*k
  WT.append(l);j=0
  for c in s.split('|'):
    n=len(c.split());CAP.append(l[j:j+n]);j+=n
  CH.append(round(CH[i]+V+d+PAUSE[i],2))
END=round(CH[-1]+.2,2)
def at(i,word,n=0):return [a for a,w in WT[i] if w.lower().strip(',.:?').startswith(word)][n]
HIT=dict(true=at(0,'true'),wed=at(0,'wedding'),mostly=at(1,'partly'),chip=at(1,'chip'),poems=at(1,'poems'),group=at(1,'wedding'),tiny=at(2,'tiny'),daughter=at(2,'daughter'),employee=at(3,'employee'),egged=at(3,'egged'),internet=at(4,'internet'),love=at(4,'approved'),helpers=at(5,'helpers'),check=at(5,'check'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,HIT=HIT))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:8]],end=END),open('voice.json','w'))
H=HIT;w=lambda t,l=.4:[round(max(t,.02),2),"whoosh",{"len":l}];r=lambda t:round(max(t,.02),2)
c=[w(.02,.5),[.4,"pop"],[r(H['wed']),"pop_hi"],[r(H['true']-.05),"stamp"],w(CH[1]-.2),[r(H['mostly']),"stamp"],[r(H['chip']),"tick"],[r(H['poems']),"pop"],[r(H['group']),"chime"],w(CH[2]-.15),[r(H['tiny']),"pop_hi"],[r(H['daughter']),"chime"],w(CH[3]-.2),[r(H['employee']),"pop"],w(CH[4]-.2),[r(H['internet']-.1),"stamp"],[r(H['love']),"stamp"],w(CH[5]-.2),[r(H['helpers']),"pop"],[r(H['check']),"chime"],w(CH[6]-.2),[r(CH[6]+.15),"pop"],w(CH[7]-.15),[r(CH[7]+.2),"pop_hi"],w(CH[8]-.25)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END)
