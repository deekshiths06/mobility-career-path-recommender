from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
cases=[
 ('student common IT', {'user_type':'Student','age':21,'gender':'Male','state':'Karnataka','city':'Bangalore','location':'Bangalore','highest_qualification':'B.Tech','stream':'CSE','fields_of_interest':'Software Development','preferred_work_style':'Hybrid','work_type_interest':'Technical','target_career':'Software Engineer'}),
 ('student Astronaut', {'user_type':'Student','age':20,'gender':'Female','state':'Kerala','city':'Kochi','location':'Kochi','highest_qualification':'B.Tech','stream':'Mechanical','fields_of_interest':'Design','preferred_work_style':'Hybrid','work_type_interest':'Technical','target_career':'Astronaut','custom_target_career':'Astronaut'}),
 ('student Aeronautical Engineer', {'user_type':'Student','age':19,'gender':'Male','state':'Tamil Nadu','city':'Chennai','location':'Chennai','highest_qualification':'12th','stream':'Science','fields_of_interest':'Design','preferred_work_style':'Hybrid','work_type_interest':'Technical','target_career':'Aeronautical Engineer','custom_target_career':'Aeronautical Engineer'}),
 ('student healthcare', {'user_type':'Student','age':22,'gender':'Female','state':'Delhi','city':'Delhi','location':'Delhi','highest_qualification':'B.Sc','stream':'Biology','fields_of_interest':'Data Science','preferred_work_style':'Office','work_type_interest':'Social','target_career':'Doctor','custom_target_career':'Doctor'}),
 ('student business', {'user_type':'Student','age':21,'gender':'Male','state':'Maharashtra','city':'Mumbai','location':'Mumbai','highest_qualification':'BBA','stream':'Commerce','fields_of_interest':'Management','preferred_work_style':'Hybrid','work_type_interest':'Analytical','target_career':'Business Manager'}),
 ('student custom', {'user_type':'Student','age':20,'gender':'Female','state':'Telangana','city':'Hyderabad','location':'Hyderabad','highest_qualification':'B.Des','stream':'Design','fields_of_interest':'Design','preferred_work_style':'Remote','work_type_interest':'Creative','target_career':'Sustainable Fashion Strategist','custom_target_career':'Sustainable Fashion Strategist'}),
 ('employee same industry', {'user_type':'Employee','age':28,'gender':'Male','state':'Karnataka','city':'Bangalore','location':'Bangalore','highest_qualification':'B.Tech','stream':'CSE','fields_of_interest':'Software Development','preferred_work_style':'Hybrid','work_type_interest':'Technical','job_title':'Software Engineer','current_industry':'Information Technology','years_experience':4,'target_career':'Backend Developer'}),
 ('employee unrelated switch', {'user_type':'Employee','age':32,'gender':'Female','state':'Maharashtra','city':'Pune','location':'Pune','highest_qualification':'B.Com','stream':'Commerce','fields_of_interest':'Management','preferred_work_style':'Office','work_type_interest':'Analytical','job_title':'Accountant','current_industry':'Finance','years_experience':8,'target_career':'Data Scientist'}),
]
for name,p in cases:
    r=client.post('/api/v1/recommend', json=p)
    b=r.json()
    ok=r.status_code==200
    pathway=b.get('pathway',{})
    stages=pathway.get('stages',[])
    print(name,'status=',r.status_code,'supported=',b.get('supported_by_dataset'),'stages=',len(stages),'route=',pathway.get('route_type'))
    if not ok: print(' ERR',b)
