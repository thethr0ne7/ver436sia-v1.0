import re
from app.models import FragmentResult, DecisionCard

RULES={
'T1':['образован','спо','колледж','вуз','обучен','кадр'],
'T2':['промышлен','производств','автоматизац','роботизац','оборудован','экспорт'],
'T3':['цифров','искусственн','ии','данн','платформ','технолог']}

def analyze_text(text: str):
    parts=[p.strip() for p in re.split(r'(?<=[.!?])\s+|\n+',re.sub(r'\s+',' ',text).strip()) if p.strip()] or [text.strip()]
    fragments=[]; counts={'T1':0,'T2':0,'T3':0}
    for i,p in enumerate(parts,1):
        scores={k:sum(w in p.lower() for w in ws) for k,ws in RULES.items()}
        tr=max(('T1','T2','T3'),key=lambda k:scores[k]); matched=scores[tr]
        counts[tr]+=1
        fragments.append(FragmentResult(fragment_id=f'F-{i}',text=p,trajectory=tr,basis='keyword_match' if matched else 'fallback',confidence='High' if matched>=2 else 'Medium' if matched else 'Low',is_disputed_candidate=matched==0))
    dom=max(counts,key=counts.get)
    names={'T1':'Образование и человеческий капитал','T2':'Промышленность и производство','T3':'Цифровизация и технологии'}
    cards=[DecisionCard(narrative=names[dom],question='Какой государственный контур усиливается?',interpretation=f'В тексте доминирует траектория {dom}.',action='Проверить вывод по официальным источникам и сохранить подтверждающие ссылки.')]
    summary={'total':len(fragments),**counts,'dominant_trajectory':dom,'verified_reality_data':False,'warning':'Тестовая сборка использует локальные правила; реальные госисточники не подключены.'}
    return fragments,cards,summary
