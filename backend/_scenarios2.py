from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
# Student placement-oriented
p={'user_type':'Student','age':21,'gender':'Male','state':'Karnataka','city':'Bangalore','location':'Bangalore','highest_qualification':'B.Tech','stream':'CSE','fields_of_interest':'Software Development','preferred_work_style':'Hybrid','work_type_interest':'Technical','target_career':'Software Engineer'}
r=client.post('/api/v1/recommend',json=p).json()
lp=r['learning'].get('learning_plan',{})
print('student plan', lp.get('recommended_for_user'))
print('student placement items', lp.get('student',{}).get('placement_prep',[])[:3])
# employee professional dev
p2={'user_type':'Employee','age':35,'gender':'Female','state':'Maharashtra','city':'Mumbai','location':'Mumbai','highest_qualification':'MBA','stream':'Management','fields_of_interest':'Management','preferred_work_style':'Office','work_type_interest':'Analytical','job_title':'Operations Manager','current_industry':'Manufacturing','years_experience':10,'target_career':'Product Manager','custom_target_career':'Product Manager'}
r2=client.post('/api/v1/recommend',json=p2).json()
lp2=r2['learning'].get('learning_plan',{})
print('employee plan', lp2.get('recommended_for_user'))
print('employee items', lp2.get('employee',{}).get('transition_prep',[])[:3])
# non-tech: no mandatory programming check
p3={'user_type':'Student','age':20,'gender':'Female','state':'Kerala','city':'Kochi','location':'Kochi','highest_qualification':'BA','stream':'English','fields_of_interest':'Marketing','preferred_work_style':'Hybrid','work_type_interest':'Creative','target_career':'Teacher','custom_target_career':'Teacher'}
r3=client.post('/api/v1/recommend',json=p3).json()
skills=[s['skill'].lower() for s in r3['skill_gap']['missing_skills']]
print('teacher missing has programming', any('programming' in s or 'python' in s or 'java'==s for s in skills))
print('teacher top missing', skills[:5])
