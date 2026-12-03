"""Final terminology/clarity refinements after direct English comparison."""
import json
from pathlib import Path
w=Path(__file__).resolve().parent;p=w/'corrections.json';r=json.loads(p.read_text())
for key,value in r.items():
 value=value.replace('འགྲུལ་རྒྱུག་མ་དངུལ','བརྗེ་སོར་རྒྱུ་དངོས')
 value=value.replace('བརྒྱུད་འབྲེལ','དྲ་བ')
 for old,new in [('ལས་སྟེགས་ཀྱི་གནས་ཚད','ལས་སྟེགས་ཀྱི་ཚད་གཞི'),('དྲ་བ་གྱི་གནས་ཚད','དྲ་བའི་ཚད་གཞི'),('ཉུང་མཐའི་གནས་ཚད','ཉུང་མཐའི་ཚད་གཞི'),('ལག་ལེན་འཐབ་ཚུགས་པའི་གནས་ཚད','ལག་ལེན་འཐབ་ཚུགས་པའི་ཚད་གཞི'),('CLC དྲ་བ་དངུལ་ཁུངས','CLC དྲ་བའི་དངུལ་ཁུངས')]:value=value.replace(old,new)
 r[key]=value
r['33']=r['33'].replace('འཐུས་ཀྱི་བུ་ལོན་ཐབས་ལམ','འཐུས་ལུ་འཇུག་ནིའི་ཀེ་རི་ཌིཊ་ (fee credits) ཐབས་ལམ')
r['38']=r['38'].replace('གན་རྒྱའི་ཆ་ཤས་གཅིག','གཞི་བཀོད་འདིའི་གན་རྒྱ་ཆ་ཤས་གཅིག')
r['59']=r['59'].replace('ཚད་འཛིན་མ་འདྲཝ་སྤང་ནི','གཅིག་དབང་སྤང་ནི')
r['91']='འཛིན་སྐྱོང་བཅུད་དོན།'
r['103']='དངུལ་ཁུངས་བརྗེ་སོར་གྱི་དངུལ་བསྡོམས་ $320,692'
r['145']=r['145'].replace('འཛིན་ཤོག་ཕྱིར་བཏོན','འཛིན་ཤོག་ལག་ལེན་ལས་བཏོན་ནི').replace('དངུལ་ཁུངས་ཕྱིར་བཏོན','དངུལ་ཁུངས་ལག་ལེན་ལས་བཏོན་ནི').replace('འཐོབ་ཚུགས་པའི་ཕྱིར་བཏོན','འཐོབ་ཚུགས་པའི་རྒྱུ་དངོས་ལེན་ནི').replace('མེ་བཏང་ནི','ཊོ་ཀེན་གྲངས་ཚད་རྩ་མེད་གཏང་ནི་ (burn)')
r['167']='ཞབས་ཏོག་འགོ་འདྲེན་པ་དང་དྲ་བའི་ལྟ་རྟོག་པ'
r['16']=r['16'].replace('**ལག་ལེན་འཐབ་མི་དང་དྲ་བ་ལྟ་རྟོག་པ:**','**'+r['167']+':**')
assert len(r)==174
p.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');print('Refined liquidity, standards, network, fee credits, stewardship, volume and retirement distinctions.')
