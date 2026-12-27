node -e "const fs=require('fs');const o={};for(const k of 'abcdefghi')o[k]=JSON.parse(fs.readFileSync('mf/'+k+'.json'));fs.writeFileSync('labels.js','window.LB='+JSON.stringify(o)+';')"
