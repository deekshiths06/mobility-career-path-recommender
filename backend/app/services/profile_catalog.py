from typing import Any

from app.services.catalog import career_names

SECTORS: list[dict[str, Any]] = [
    {
        "id": "information_technology",
        "label": "IT and Software",
        "specializations": ["Software Development", "Web Development", "Cloud Computing", "Data Science", "Cybersecurity", "Quality Assurance", "DevOps", "Mobile Application Development"],
        "roles": ["Software Engineer", "Frontend Developer", "Backend Developer", "Full Stack Developer", "Data Analyst", "Data Scientist", "Machine Learning Engineer", "Cybersecurity Analyst", "Ethical Hacker", "Security Engineer", "UI/UX Designer", "Product Designer"],
        "skills": ["Python", "Java", "JavaScript", "SQL", "React", "Node.js", "Data Analysis", "HTML/CSS", "Cloud Computing", "Cybersecurity", "Testing", "Problem Solving"],
        "dataset_interests": ["Software Development", "Data Science", "AI/ML", "Cybersecurity", "Design"],
    },
    {
        "id": "engineering_core",
        "label": "Engineering and Technology",
        "specializations": ["Mechanical Engineering", "Civil Engineering", "Electrical Engineering", "Electronics Engineering", "Chemical Engineering", "Instrumentation", "Manufacturing Engineering", "Automobile Engineering"],
        "roles": ["Mechanical Engineer", "Civil Engineer", "Electrical Engineer", "Electronics Engineer", "Production Engineer", "Quality Engineer", "Project Engineer", "Operations Manager"],
        "skills": ["Engineering Design", "AutoCAD", "Project Management", "Quality Control", "Problem Solving", "Safety Practices", "Data Analysis", "Teamwork"],
        "dataset_interests": ["Management", "Software Development"],
    },
    {
        "id": "healthcare",
        "label": "Healthcare and Medicine",
        "specializations": ["Nursing", "Medicine", "Dental Sciences", "Public Health", "Medical Laboratory Technology", "Physiotherapy", "Healthcare Management", "Medical Records"],
        "roles": ["Nurse", "Physician", "Lab Technician", "Public Health Officer", "Healthcare Administrator", "Medical Representative"],
        "skills": ["Patient Care", "Clinical Documentation", "Pharmacology", "Healthcare Compliance", "Data Analysis", "Communication", "Empathy", "Teamwork"],
        "dataset_interests": ["Data Science", "Management"],
    },
    {
        "id": "pharmacy",
        "label": "Pharmacy",
        "specializations": ["Pharmaceutics", "Pharmaceutical Chemistry", "Pharmacology", "Pharmacognosy", "Clinical Pharmacy", "Regulatory Affairs", "Pharmaceutical Management"],
        "roles": ["Pharmacist", "Clinical Pharmacist", "Regulatory Affairs Executive", "Medical Representative", "Quality Assurance Executive", "Pharmaceutical Researcher"],
        "skills": ["Pharmacology", "Drug Safety", "Regulatory Compliance", "Quality Control", "Documentation", "Communication", "Data Analysis"],
        "dataset_interests": ["Data Science", "Management"],
    },
    {
        "id": "biotechnology",
        "label": "Biotechnology and Life Sciences",
        "specializations": ["Genetic Engineering", "Microbiology", "Biochemistry", "Bioinformatics", "Cell Culture", "Immunology", "Environmental Biotechnology"],
        "roles": ["Biotechnologist", "Research Assistant", "Lab Analyst", "Bioinformatics Analyst", "Quality Control Analyst", "Scientific Officer"],
        "skills": ["Laboratory Techniques", "Bioinformatics", "Data Analysis", "Research Methods", "Documentation", "Problem Solving", "Communication"],
        "dataset_interests": ["Data Science", "AI/ML"],
    },
    {
        "id": "education",
        "label": "Education and Teaching",
        "specializations": ["School Teaching", "Higher Education", "Special Education", "Early Childhood Education", "Educational Technology", "Counselling", "Curriculum Design", "Adult Education"],
        "roles": ["Teacher", "Lecturer", "Education Coordinator", "Counsellor", "Instructional Designer", "Education Researcher", "Training Officer"],
        "skills": ["Teaching", "Communication", "Curriculum Design", "Classroom Management", "Counselling", "Research Methods", "Leadership", "Teamwork"],
        "dataset_interests": ["Management", "Design", "Data Science"],
    },
    {
        "id": "research_development",
        "label": "Research and Development",
        "specializations": ["Applied Research", "Product Research", "Industrial Research", "Clinical Research", "Policy Research", "Market Research", "Laboratory Research"],
        "roles": ["Research Assistant", "Research Officer", "Research Analyst", "Scientific Officer", "Innovation Lead", "Research Coordinator"],
        "skills": ["Research Methods", "Data Analysis", "Documentation", "Problem Solving", "Communication", "Experimental Design"],
        "dataset_interests": ["Data Science", "AI/ML"],
    },
    {
        "id": "banking_finance",
        "label": "Banking and Finance",
        "specializations": ["Banking Operations", "Financial Analysis", "Investment Banking", "Insurance", "Risk Management", "Fintech", "Auditing"],
        "roles": ["Bank Officer", "Financial Analyst", "Auditor", "Risk Analyst", "Insurance Officer", "Investment Advisor", "Finance Manager"],
        "skills": ["Financial Analysis", "Risk Management", "Excel", "Compliance", "Data Analysis", "Communication", "Attention to Detail"],
        "dataset_interests": ["Data Science", "Management"],
    },
    {
        "id": "commerce_accounting",
        "label": "Commerce and Accounting",
        "specializations": ["Accounting", "Auditing", "Taxation", "Cost Accounting", "Business Statistics", "Financial Reporting", "Corporate Law"],
        "roles": ["Accountant", "Auditor", "Tax Consultant", "Finance Executive", "Bookkeeper", "Accounts Manager", "Compliance Executive"],
        "skills": ["Accounting", "Taxation", "Auditing", "Excel", "Financial Reporting", "Compliance", "Data Analysis", "Attention to Detail"],
        "dataset_interests": ["Data Science", "Management"],
    },
    {
        "id": "business_management",
        "label": "Business and Management",
        "specializations": ["General Management", "Marketing", "Human Resources", "Operations", "Entrepreneurship", "Business Analytics", "Project Management", "Supply Chain Management"],
        "roles": ["Business Manager", "Operations Manager", "Project Manager", "Marketing Executive", "Digital Marketing Specialist", "HR Executive", "Business Analyst", "Entrepreneur"],
        "skills": ["Leadership", "Project Management", "Communication", "Business Analysis", "Marketing", "Problem Solving", "Teamwork", "Time Management"],
        "dataset_interests": ["Management", "Marketing", "Data Science"],
    },
    {
        "id": "government",
        "label": "Government and Public Services",
        "specializations": ["Public Administration", "Policy Research", "Urban Planning", "Public Health", "Revenue Administration", "Social Welfare", "Law and Governance"],
        "roles": ["Administrative Officer", "Policy Analyst", "Public Service Officer", "Urban Planner", "Programme Officer", "Research Officer", "Social Welfare Officer"],
        "skills": ["Public Administration", "Policy Analysis", "Research Methods", "Documentation", "Communication", "Leadership", "Data Analysis"],
        "dataset_interests": ["Management", "Data Science"],
    },
    {
        "id": "agriculture",
        "label": "Agriculture and Agritech",
        "specializations": ["Agronomy", "Horticulture", "Soil Science", "Agricultural Engineering", "Animal Husbandry", "Agri Business", "Precision Farming"],
        "roles": ["Agronomist", "Agricultural Officer", "Agri Business Manager", "Extension Officer", "Farm Manager", "Agri Tech Analyst"],
        "skills": ["Soil Science", "Crop Management", "Data Analysis", "Agricultural Machinery", "Business Analysis", "Communication", "Problem Solving"],
        "dataset_interests": ["Management", "Data Science"],
    },
    {
        "id": "manufacturing",
        "label": "Manufacturing and Production",
        "specializations": ["Production Management", "Quality Management", "Industrial Engineering", "Tool Design", "Plant Maintenance", "Lean Manufacturing", "Operations Management"],
        "roles": ["Production Manager", "Quality Engineer", "Manufacturing Engineer", "Plant Supervisor", "Industrial Engineer", "Operations Manager", "Maintenance Engineer"],
        "skills": ["Production Planning", "Quality Control", "Lean Manufacturing", "Project Management", "Safety Practices", "Problem Solving", "Teamwork", "Data Analysis"],
        "dataset_interests": ["Management", "Software Development"],
    },
    {
        "id": "construction",
        "label": "Construction and Infrastructure",
        "specializations": ["Civil Construction", "Structural Engineering", "Project Management", "Quantity Surveying", "Urban Infrastructure", "Safety Management", "Environmental Engineering"],
        "roles": ["Civil Engineer", "Site Engineer", "Project Manager", "Quantity Surveyor", "Safety Officer", "Structural Engineer", "Infrastructure Planner"],
        "skills": ["AutoCAD", "Structural Design", "Project Management", "Safety Practices", "Budgeting", "Quality Control", "Teamwork"],
        "dataset_interests": ["Management", "Software Development"],
    },
    {
        "id": "law",
        "label": "Law and Legal Services",
        "specializations": ["Civil Law", "Criminal Law", "Corporate Law", "Intellectual Property", "Environmental Law", "Labour Law", "Legal Research", "Alternative Dispute Resolution"],
        "roles": ["Advocate", "Legal Assistant", "Corporate Counsel", "Legal Researcher", "Compliance Officer", "Contract Manager", "Paralegal"],
        "skills": ["Legal Research", "Contract Drafting", "Communication", "Analytical Thinking", "Documentation", "Negotiation", "Attention to Detail"],
        "dataset_interests": ["Management", "Data Science"],
    },
    {
        "id": "media",
        "label": "Media and Journalism",
        "specializations": ["Journalism", "Mass Communication", "Digital Media", "Public Relations", "Advertising", "Film Studies", "Content Writing", "Broadcasting"],
        "roles": ["Journalist", "Content Writer", "Digital Media Executive", "Public Relations Executive", "Advertising Executive", "Video Editor", "Social Media Manager"],
        "skills": ["Writing", "Communication", "Content Strategy", "SEO", "Creativity", "Video Editing", "Social Media", "Research Methods"],
        "dataset_interests": ["Marketing", "Design"],
    },
    {
        "id": "arts_design",
        "label": "Arts and Design",
        "specializations": ["Fine Arts", "Graphic Design", "UI/UX Design", "Interior Design", "Animation", "Visual Communication", "Performing Arts"],
        "roles": ["Graphic Designer", "UI/UX Designer", "Product Designer", "Interior Designer", "Animator", "Creative Director"],
        "skills": ["Creativity", "Design Thinking", "Visual Communication", "Figma", "Adobe Creative Suite", "Prototyping", "Communication", "Problem Solving"],
        "dataset_interests": ["Design"],
    },
    {
        "id": "fashion_textiles",
        "label": "Fashion and Textiles",
        "specializations": ["Fashion Design", "Textile Science", "Apparel Production", "Merchandising", "Fashion Marketing", "Garment Technology"],
        "roles": ["Fashion Designer", "Textile Designer", "Merchandiser", "Apparel Production Executive", "Fashion Marketing Executive", "Quality Inspector"],
        "skills": ["Design Thinking", "Textile Knowledge", "Merchandising", "Quality Control", "Creativity", "Communication"],
        "dataset_interests": ["Design", "Marketing"],
    },
    {
        "id": "hospitality",
        "label": "Hospitality and Tourism",
        "specializations": ["Hotel Management", "Tourism Management", "Food and Beverage Service", "Travel Operations", "Event Management", "Culinary Arts", "Customer Service"],
        "roles": ["Hotel Manager", "Front Office Executive", "Tourism Officer", "Chef", "Event Manager", "Travel Consultant", "Customer Service Executive"],
        "skills": ["Customer Service", "Communication", "Teamwork", "Event Planning", "Hospitality Operations", "Problem Solving", "Time Management"],
        "dataset_interests": ["Management", "Marketing"],
    },
    {
        "id": "retail_ecommerce",
        "label": "Retail and E-commerce",
        "specializations": ["Retail Management", "E-commerce Operations", "Merchandising", "Digital Marketing", "Customer Experience", "Inventory Management", "Sales Management"],
        "roles": ["Retail Manager", "E-commerce Executive", "Merchandiser", "Digital Marketing Specialist", "Sales Executive", "Customer Experience Executive", "Inventory Manager"],
        "skills": ["Retail Operations", "SEO", "Data Analysis", "Customer Service", "Inventory Management", "Marketing", "Communication"],
        "dataset_interests": ["Marketing", "Management"],
    },
    {
        "id": "logistics",
        "label": "Logistics and Supply Chain",
        "specializations": ["Supply Chain Management", "Logistics Operations", "Warehousing", "Transportation Management", "Procurement", "Inventory Planning", "International Trade"],
        "roles": ["Logistics Manager", "Supply Chain Analyst", "Warehouse Manager", "Procurement Officer", "Transport Planner", "Operations Manager"],
        "skills": ["Supply Chain", "Inventory Planning", "Data Analysis", "Vendor Management", "Logistics Operations", "Problem Solving", "Time Management"],
        "dataset_interests": ["Management", "Data Science", "Software Development"],
    },
    {
        "id": "transportation_aviation",
        "label": "Transportation and Aviation",
        "specializations": ["Airport Operations", "Aviation Safety", "Flight Operations", "Ground Handling", "Rail Operations", "Road Transport Management", "Traffic Planning"],
        "roles": ["Airport Operations Executive", "Flight Operations Officer", "Safety Officer", "Transport Planner", "Rail Operations Manager", "Fleet Manager"],
        "skills": ["Safety Practices", "Operations Management", "Scheduling", "Communication", "Problem Solving", "Teamwork"],
        "dataset_interests": ["Management"],
    },
    {
        "id": "telecommunications",
        "label": "Telecommunications",
        "specializations": ["Network Engineering", "Telecom Operations", "Wireless Communication", "Fiber Networks", "Customer Care", "Network Security"],
        "roles": ["Network Engineer", "Telecom Executive", "RF Engineer", "Network Analyst", "Customer Care Executive", "Field Engineer"],
        "skills": ["Networking", "Telecom Systems", "Troubleshooting", "Data Analysis", "Communication", "Problem Solving"],
        "dataset_interests": ["Software Development", "Management"],
    },
    {
        "id": "energy_power",
        "label": "Energy and Power",
        "specializations": ["Power Generation", "Renewable Energy", "Electrical Distribution", "Energy Management", "Solar Energy", "Wind Energy"],
        "roles": ["Power Plant Engineer", "Energy Analyst", "Solar Engineer", "Electrical Engineer", "Energy Manager", "Field Engineer"],
        "skills": ["Electrical Systems", "Energy Management", "Safety Practices", "Data Analysis", "Project Management", "Problem Solving"],
        "dataset_interests": ["Management", "Software Development"],
    },
    {
        "id": "environment",
        "label": "Environment and Sustainability",
        "specializations": ["Environmental Science", "Sustainability", "Climate Change", "Waste Management", "Water Resources", "Green Energy", "Biodiversity"],
        "roles": ["Environmental Officer", "Sustainability Analyst", "Climate Researcher", "Waste Management Officer", "Water Resource Officer", "Environmental Consultant"],
        "skills": ["Environmental Science", "Sustainability", "Data Analysis", "Research Methods", "Communication", "Problem Solving", "Project Management"],
        "dataset_interests": ["Data Science", "Management"],
    },
    {
        "id": "social_work",
        "label": "Social Work and NGOs",
        "specializations": ["Social Work", "Community Development", "Child Development", "Gerontology", "Women and Gender Studies", "Rural Development", "NGO Management", "Counselling"],
        "roles": ["Social Worker", "Community Development Officer", "Counsellor", "Programme Officer", "NGO Manager", "Child Development Officer", "Welfare Officer"],
        "skills": ["Counselling", "Community Work", "Communication", "Empathy", "Research Methods", "Project Management", "Teamwork"],
        "dataset_interests": ["Management", "Data Science"],
    },
    {
        "id": "sports",
        "label": "Sports and Fitness",
        "specializations": ["Sports Science", "Physical Education", "Sports Training", "Sports Management", "Nutrition", "Rehabilitation", "Sports Psychology"],
        "roles": ["Sports Coach", "Fitness Trainer", "Sports Analyst", "Physiotherapist", "Sports Manager", "Nutritionist", "Physical Education Teacher"],
        "skills": ["Fitness Training", "Sports Psychology", "Nutrition", "Communication", "Leadership", "Data Analysis", "Teamwork"],
        "dataset_interests": ["Management", "Data Science"],
    },
    {
        "id": "defence_security",
        "label": "Defence and Security",
        "specializations": ["Defence Technology", "Security Management", "Cyber Security", "Logistics Security", "Surveillance", "Disaster Response"],
        "roles": ["Security Officer", "Defence Technician", "Cyber Security Analyst", "Intelligence Analyst", "Safety Officer", "Emergency Response Officer"],
        "skills": ["Security Practices", "Cybersecurity", "Discipline", "Communication", "Problem Solving", "Teamwork"],
        "dataset_interests": ["Cybersecurity", "Management"],
    },
    {
        "id": "real_estate",
        "label": "Real Estate",
        "specializations": ["Real Estate Sales", "Property Management", "Valuation", "Construction Project Management", "Urban Planning", "Facilities Management"],
        "roles": ["Real Estate Agent", "Property Manager", "Valuer", "Facilities Manager", "Site Coordinator", "Sales Executive"],
        "skills": ["Sales", "Negotiation", "Property Knowledge", "Documentation", "Communication", "Project Management"],
        "dataset_interests": ["Management", "Marketing"],
    },
    {
        "id": "automobile",
        "label": "Automobile Industry",
        "specializations": ["Automobile Engineering", "Vehicle Maintenance", "EV Technology", "Automotive Design", "Service Management", "Quality Testing"],
        "roles": ["Automobile Engineer", "Service Manager", "Vehicle Technician", "EV Technician", "Quality Engineer", "Design Engineer"],
        "skills": ["Automobile Systems", "Troubleshooting", "Safety Practices", "Quality Control", "Problem Solving", "Teamwork"],
        "dataset_interests": ["Management", "Software Development"],
    },
    {
        "id": "food_processing",
        "label": "Food Processing",
        "specializations": ["Food Technology", "Food Safety", "Quality Control", "Packaging", "Dairy Technology", "Product Development"],
        "roles": ["Food Technologist", "Quality Control Analyst", "Production Supervisor", "Packaging Executive", "Food Safety Officer", "Product Developer"],
        "skills": ["Food Safety", "Quality Control", "Processing Operations", "Documentation", "Problem Solving", "Teamwork"],
        "dataset_interests": ["Management", "Data Science"],
    },
    {
        "id": "mining_minerals",
        "label": "Mining and Minerals",
        "specializations": ["Mining Engineering", "Mineral Exploration", "Geology", "Mine Safety", "Mineral Processing", "Environmental Management"],
        "roles": ["Mining Engineer", "Geologist", "Mine Safety Officer", "Mineral Processing Executive", "Surveyor", "Operations Supervisor"],
        "skills": ["Geology", "Mining Operations", "Safety Practices", "Data Analysis", "Documentation", "Problem Solving"],
        "dataset_interests": ["Management"],
    },
    {
        "id": "aerospace",
        "label": "Aerospace",
        "specializations": ["Aeronautical Engineering", "Aerospace Design", "Avionics", "Aircraft Maintenance", "Aerodynamics", "Space Technology"],
        "roles": ["Aerospace Engineer", "Avionics Engineer", "Aircraft Maintenance Engineer", "Design Engineer", "Systems Engineer", "Research Assistant"],
        "skills": ["Engineering Design", "Aerodynamics", "Avionics", "Problem Solving", "Data Analysis", "Safety Practices"],
        "dataset_interests": ["Software Development", "Management"],
    },
    {
        "id": "consulting",
        "label": "Consulting and Professional Services",
        "specializations": ["Management Consulting", "IT Consulting", "Financial Consulting", "HR Consulting", "Legal Consulting", "Operations Consulting"],
        "roles": ["Consultant", "Business Analyst", "Advisory Associate", "Project Manager", "Operations Analyst", "Client Manager"],
        "skills": ["Business Analysis", "Communication", "Problem Solving", "Project Management", "Data Analysis", "Client Management"],
        "dataset_interests": ["Management", "Data Science"],
    },
    {
        "id": "entrepreneurship",
        "label": "Entrepreneurship and Startups",
        "specializations": ["Startup Operations", "Product Management", "Business Development", "Fundraising", "Venture Support", "Social Entrepreneurship"],
        "roles": ["Founder", "Startup Operations Executive", "Business Development Executive", "Product Manager", "Venture Associate", "Entrepreneur"],
        "skills": ["Business Analysis", "Leadership", "Product Management", "Communication", "Problem Solving", "Marketing"],
        "dataset_interests": ["Management", "Marketing"],
    },
    {
        "id": "other",
        "label": "Other / Interdisciplinary",
        "specializations": [],
        "roles": [],
        "skills": [],
        "dataset_interests": [],
    },
]

SECTOR_ALIASES: dict[str, str] = {
    "information technology": "information_technology",
    "information technology and software": "information_technology",
    "it": "information_technology",
    "software": "information_technology",
    "engineering and core industries": "engineering_core",
    "core engineering": "engineering_core",
    "healthcare and life sciences": "healthcare",
    "health care": "healthcare",
    "medical": "healthcare",
    "education and research": "education",
    "teaching": "education",
    "research": "research_development",
    "manufacturing": "manufacturing",
    "media and communication": "media",
    "arts design and creative industries": "arts_design",
    "arts design and creative": "arts_design",
    "social work and development": "social_work",
    "environmental science and sustainability": "environment",
    "environmental science": "environment",
    "other sectors": "other",
    "other": "other",
    "marketing": "business_management",
    "operations": "business_management",
}


def resolve_sector_id(value: object) -> str | None:
    normalized = " ".join(str(value or "").strip().casefold().split())
    if not normalized:
        return None
    for sector in SECTORS:
        if normalized in {sector["id"].casefold(), sector["label"].casefold()}:
            return sector["id"]
    return SECTOR_ALIASES.get(normalized)


EDUCATION_LEVELS: list[dict[str, Any]] = [
    {
        "id": "school",
        "label": "School education",
        "fields": [
            {"key": "class_grade", "label": "Class", "type": "select", "options": ["5th", "6th", "7th", "8th", "9th", "10th"], "required": True},
            {"key": "board", "label": "Board", "type": "select", "options": ["CBSE", "ICSE", "State Board", "IB", "Cambridge", "Other / Not listed"], "required": True},
            {"key": "academic_stream", "label": "Academic stream", "type": "select", "options": ["General", "Science", "Commerce", "Arts / Humanities", "Vocational", "Not applicable"], "required": False},
            {"key": "subjects_of_interest", "label": "Subjects of interest", "type": "multi", "options": ["Mathematics", "Science", "English", "History", "Geography", "Economics", "Commerce", "Computer Science", "Art", "Physical Education"], "required": False},
        ],
        "qualifications": ["10th", "8th", "9th"],
    },
    {
        "id": "higher_secondary",
        "label": "Higher secondary / PUC / Intermediate",
        "fields": [
            {"key": "academic_stream", "label": "Stream", "type": "select", "options": ["Science", "Commerce", "Arts / Humanities", "Vocational"], "required": True},
            {"key": "board", "label": "Board", "type": "select", "options": ["CBSE", "ICSE", "State Board", "IB", "Cambridge", "Other / Not listed"], "required": True},
            {"key": "subjects_of_interest", "label": "Subjects", "type": "multi", "options": ["Physics", "Chemistry", "Mathematics", "Biology", "Computer Science", "Accountancy", "Business Studies", "Economics", "History", "Political Science", "Psychology", "Fine Arts"], "required": False},
            {"key": "completion_status", "label": "Completion status", "type": "select", "options": ["Pursuing", "Completed", "Repeater", "Other"], "required": True},
        ],
        "qualifications": ["12th"],
    },
    {
        "id": "diploma",
        "label": "Diploma",
        "fields": [
            {"key": "diploma_discipline", "label": "Diploma discipline", "type": "search", "options": ["Engineering", "Pharmacy", "Nursing", "Management", "Computer Applications", "Design", "Hotel Management", "Agriculture", "Industrial Electronics", "Civil Engineering", "Mechanical Engineering", "Electrical Engineering", "Other / Not listed"], "required": True},
            {"key": "specialization", "label": "Specialization", "type": "search", "options": [], "required": False},
            {"key": "institution", "label": "Institution", "type": "text", "options": [], "required": False},
            {"key": "completion_status", "label": "Completion status", "type": "select", "options": ["Pursuing", "Completed", "Discontinued", "Other"], "required": True},
            {"key": "grade_cgpa_percentage", "label": "CGPA / percentage", "type": "number", "options": [], "required": False},
        ],
        "qualifications": ["Diploma"],
    },
    {
        "id": "iti_vocational",
        "label": "ITI / Vocational education",
        "fields": [
            {"key": "iti_trade", "label": "Trade", "type": "search", "options": ["Electrician", "Fitter", "Welder", "Machinist", "Mechanic", "Plumber", "Carpenter", "Hairdresser", "Nursing Assistant", "Computer Operator", "Agricultural Worker", "Other / Not listed"], "required": True},
            {"key": "certification_name", "label": "Certification", "type": "search", "options": ["NCVT Certificate", "State Certificate", "Skill India Certificate", "Other / Not listed"], "required": False},
            {"key": "completion_status", "label": "Completion status", "type": "select", "options": ["Pursuing", "Completed", "Discontinued", "Other"], "required": True},
        ],
        "qualifications": ["ITI", "Vocational certificate"],
    },
    {
        "id": "undergraduate",
        "label": "Undergraduate",
        "fields": [
            {"key": "highest_qualification", "label": "Degree type", "type": "search", "options": ["BA", "BSc", "BCom", "BBA", "BCA", "BE", "BTech", "BPharm", "BEd", "BSW", "BFA", "BDes", "LLB", "BAMS", "BHMS", "MBBS", "BVoc", "Other / Not listed"], "required": True},
            {"key": "academic_stream", "label": "Field of study", "type": "search", "options": [], "required": True},
            {"key": "specialization", "label": "Branch / Specialization", "type": "search", "options": [], "required": False},
            {"key": "institution", "label": "Institution", "type": "text", "options": [], "required": False},
            {"key": "current_year", "label": "Current year", "type": "select", "options": ["1st year", "2nd year", "3rd year", "4th year", "Final year", "Not applicable"], "required": False},
            {"key": "graduation_year", "label": "Graduation year", "type": "text", "options": [], "required": False},
            {"key": "grade_cgpa_percentage", "label": "CGPA / percentage", "type": "number", "options": [], "required": False},
            {"key": "grade_scale", "label": "Grade scale", "type": "select", "options": ["CGPA (10)", "CGPA (4)", "Percentage", "Grade", "Not applicable"], "required": False},
        ],
        "qualifications": ["B.Sc", "B.Tech", "BBA", "BCA", "BA", "BCom", "BPharm", "BEd", "BSW", "BFA", "BDes", "LLB"],
    },
    {
        "id": "postgraduate",
        "label": "Postgraduate",
        "fields": [
            {"key": "highest_qualification", "label": "Degree type", "type": "search", "options": ["MA", "MSc", "MCom", "MBA", "MCA", "MTech", "ME", "MPharm", "MEd", "MSW", "MFA", "MDes", "LLM", "MPH", "MPhil", "Other / Not listed"], "required": True},
            {"key": "specialization", "label": "Specialization", "type": "search", "options": [], "required": True},
            {"key": "institution", "label": "Institution", "type": "text", "options": [], "required": False},
            {"key": "completion_status", "label": "Completion status", "type": "select", "options": ["Pursuing", "Completed", "Discontinued", "Other"], "required": True},
            {"key": "grade_cgpa_percentage", "label": "CGPA / percentage", "type": "number", "options": [], "required": False},
            {"key": "grade_scale", "label": "Grade scale", "type": "select", "options": ["CGPA (10)", "CGPA (4)", "Percentage", "Grade", "Not applicable"], "required": False},
        ],
        "qualifications": ["M.Sc", "M.Tech", "MBA", "MCA", "MA", "MCom"],
    },
    {
        "id": "doctoral",
        "label": "Doctoral / PhD",
        "fields": [
            {"key": "research_field", "label": "Research field", "type": "search", "options": [], "required": True},
            {"key": "research_interests", "label": "Research interests", "type": "multi", "options": [], "required": False},
            {"key": "specialization", "label": "Research specialization", "type": "search", "options": [], "required": False},
            {"key": "institution", "label": "Institution", "type": "text", "options": [], "required": False},
            {"key": "completion_status", "label": "Completion status", "type": "select", "options": ["Pursuing", "Submitted", "Completed", "Discontinued", "Other"], "required": True},
        ],
        "qualifications": ["PhD", "Doctorate"],
    },
    {
        "id": "other_qualification",
        "label": "Other qualification",
        "fields": [
            {"key": "other_qualification", "label": "Describe your qualification", "type": "search", "options": [], "required": True},
            {"key": "institution", "label": "Institution", "type": "text", "options": [], "required": False},
            {"key": "completion_status", "label": "Completion status", "type": "select", "options": ["Pursuing", "Completed", "Discontinued", "Other"], "required": False},
        ],
        "qualifications": ["Other qualification"],
    },
]

DEGREE_TYPES: dict[str, list[str]] = {
    "humanities": ["BA", "MA", "MSW", "BEd", "MEd", "LLB", "LLM", "BFA", "MFA"],
    "science": ["BSc", "MSc", "BTech", "MTech", "BE", "ME", "BPharm", "MPharm", "MBBS", "BAMS", "BHMS"],
    "commerce": ["BCom", "MCom", "MBA", "BBA", "BCA", "MCA"],
    "vocational": ["Diploma", "ITI", "BVoc", "Vocational certificate"],
    "creative": ["BDes", "MDes", "BFA", "MFA"],
    "other": ["Other / Not listed"],
}

EMPLOYMENT_STATUSES = [
    "Employed full-time",
    "Employed part-time",
    "Contract / freelance",
    "Self-employed",
    "Unemployed / seeking work",
    "Student",
    "Career break",
    "Retired",
    "Other / Not listed",
]
EMPLOYMENT_TYPES = ["Full-time", "Part-time", "Contract", "Internship", "Freelance / gig", "Self-employed", "Apprenticeship", "Other / Not listed"]
CAREER_LEVELS = ["Student / Entry level", "Junior", "Mid-level", "Senior", "Team lead / Manager", "Director / Head", "Executive / Founder", "Other / Not listed"]
MOBILITY_GOALS = ["Promotion", "Role transition", "Specialization", "Reskilling", "Industry change", "Higher education", "Entrepreneurship", "Return to work", "Other / Not listed"]
GENDER_OPTIONS = ["Female", "Male", "Non-binary", "Prefer not to say"]
LEARNING_MODES = ["Online", "Classroom", "Hybrid"]
COURSE_PREFERENCES = ["Free courses only", "Paid courses only", "Both free and paid courses"]
BUDGET_PERIODS = ["One-time", "Monthly", "Quarterly", "Half-yearly", "Yearly"]
LEARNING_DURATIONS = [
    "Less than 1 month",
    "1–3 months",
    "3–6 months",
    "6–12 months",
    "More than 1 year",
    "Flexible / Self-paced",
]
BUDGET_BANDS = [
    "Free learning only (₹0)",
    "Below ₹1,000",
    "₹1,000–₹5,000",
    "₹5,000–₹10,000",
    "₹10,000–₹25,000",
    "₹25,000–₹50,000",
    "Above ₹50,000",
    "Custom budget",
]
TECHNICAL_SKILLS = ["C++", "Data Analysis", "HTML/CSS", "Java", "JavaScript", "Node.js", "Python", "React", "SQL"]
SOFT_SKILLS = ["Communication", "Creativity", "Leadership", "Problem Solving", "Teamwork", "Time Management"]
PROFESSIONAL_SKILLS = ["Project Management", "Client Management", "Documentation", "Leadership", "Marketing", "Negotiation", "Operations Management", "Presentation", "Research Methods", "Team Leadership"]
LANGUAGES = ["English", "Hindi", "Kannada", "Marathi", "Tamil", "Telugu", "Bengali", "Gujarati", "Malayalam", "Odia", "Punjabi", "Urdu", "Assamese", "Konkani", "Sanskrit", "Other / Not listed"]
CERTIFICATIONS = [
    "AWS",
    "Azure",
    "GCP",
    "Data Science",
    "Full Stack Development",
    "Machine Learning",
    "Python",
    "CompTIA IT Fundamentals",
    "CompTIA Security+",
    "Google Analytics",
    "Google Data Analytics",
    "Salesforce Certified Administrator",
    "SHRM-CP",
    "HRCI aPHR",
    "CFA Investment Foundations",
    "PRINCE2",
    "PMP",
    "Professional Scrum Master I",
    "ITIL",
    "AHIMA Certification",
    "HFMA Certification",
]

CAREER_CATALOG: list[dict[str, Any]] = [
    {"label":"Software Engineer","sector_id":"information_technology","keywords":["software","developer","it","programming"]},
    {"label":"Frontend Developer","sector_id":"information_technology","keywords":["web","ui","react","javascript"]},
    {"label":"Backend Developer","sector_id":"information_technology","keywords":["api","server","database"]},
    {"label":"Full Stack Developer","sector_id":"information_technology","keywords":["web","frontend","backend"]},
    {"label":"Mobile App Developer","sector_id":"information_technology","keywords":["android","ios","flutter"]},
    {"label":"Data Analyst","sector_id":"information_technology","keywords":["data","analytics","excel","sql"]},
    {"label":"Data Scientist","sector_id":"information_technology","keywords":["data","machine learning","statistics"]},
    {"label":"AI Engineer","sector_id":"information_technology","keywords":["artificial intelligence","ml","ai"]},
    {"label":"Machine Learning Engineer","sector_id":"information_technology","keywords":["ml","model","python"]},
    {"label":"Deep Learning Engineer","sector_id":"information_technology","keywords":["deep learning","neural network"]},
    {"label":"AI Researcher","sector_id":"information_technology","keywords":["research","ai","ml"]},
    {"label":"Cybersecurity Analyst","sector_id":"information_technology","keywords":["security","soc","cyber"]},
    {"label":"Security Engineer","sector_id":"information_technology","keywords":["security","infosec","application security"]},
    {"label":"Ethical Hacker","sector_id":"information_technology","keywords":["penetration testing","security"]},
    {"label":"Cloud Engineer","sector_id":"information_technology","keywords":["aws","azure","cloud"]},
    {"label":"DevOps Engineer","sector_id":"information_technology","keywords":["ci/cd","automation","cloud"]},
    {"label":"Site Reliability Engineer","sector_id":"information_technology","keywords":["sre","reliability","operations"]},
    {"label":"Network Engineer","sector_id":"telecommunications","keywords":["network","routing","switching"]},
    {"label":"Database Administrator","sector_id":"information_technology","keywords":["database","sql","dba"]},
    {"label":"QA Engineer","sector_id":"information_technology","keywords":["testing","quality assurance"]},
    {"label":"Business Analyst","sector_id":"business_management","keywords":["requirements","analysis","business"]},
    {"label":"Product Manager","sector_id":"business_management","keywords":["product","roadmap","strategy"]},
    {"label":"Project Manager","sector_id":"business_management","keywords":["project","planning","delivery"]},
    {"label":"UI/UX Designer","sector_id":"arts_design","keywords":["design","user experience","figma"]},
    {"label":"Product Designer","sector_id":"arts_design","keywords":["design","product","ux"]},
    {"label":"Graphic Designer","sector_id":"arts_design","keywords":["visual","branding","design"]},

    {"label":"Aerospace Engineer","sector_id":"aerospace","keywords":["aircraft","space","aeronautical"]},
    {"label":"Aeronautical Engineer","sector_id":"aerospace","keywords":["aircraft","aerodynamics"]},
    {"label":"Avionics Engineer","sector_id":"aerospace","keywords":["avionics","aircraft electronics"]},
    {"label":"Aircraft Maintenance Engineer","sector_id":"aerospace","keywords":["maintenance","aircraft"]},

    {"label":"Mechanical Engineer","sector_id":"engineering_core","keywords":["mechanical","manufacturing","design"]},
    {"label":"Automobile Engineer","sector_id":"automobile","keywords":["automotive","vehicle"]},
    {"label":"Civil Engineer","sector_id":"construction","keywords":["construction","structure","civil"]},
    {"label":"Electrical Engineer","sector_id":"energy_power","keywords":["electrical","power","circuits"]},
    {"label":"Electronics Engineer","sector_id":"engineering_core","keywords":["electronics","embedded"]},
    {"label":"Chemical Engineer","sector_id":"engineering_core","keywords":["chemical","process"]},
    {"label":"Industrial Engineer","sector_id":"manufacturing","keywords":["process","operations","manufacturing"]},
    {"label":"Mechatronics Engineer","sector_id":"engineering_core","keywords":["robotics","mechanical","electronics"]},
    {"label":"Robotics Engineer","sector_id":"engineering_core","keywords":["robotics","automation"]},

    {"label":"Doctor","sector_id":"healthcare","keywords":["physician","medicine","mbbs"]},
    {"label":"Nurse","sector_id":"healthcare","keywords":["nursing","patient care"]},
    {"label":"Pharmacist","sector_id":"pharmacy","keywords":["pharmacy","medication"]},
    {"label":"Medical Laboratory Technician","sector_id":"healthcare","keywords":["lab","diagnostics"]},
    {"label":"Physiotherapist","sector_id":"healthcare","keywords":["rehab","therapy"]},
    {"label":"Public Health Specialist","sector_id":"healthcare","keywords":["public health","community health"]},
    {"label":"Healthcare Administrator","sector_id":"healthcare","keywords":["hospital management","healthcare"]},
    {"label":"Biotechnologist","sector_id":"biotechnology","keywords":["biotech","lab","research"]},
    {"label":"Clinical Research Associate","sector_id":"research_development","keywords":["clinical","research"]},

    {"label":"Accountant","sector_id":"commerce_accounting","keywords":["accounting","finance","tax"]},
    {"label":"Financial Analyst","sector_id":"banking_finance","keywords":["finance","analysis","investment"]},
    {"label":"Bank Officer","sector_id":"banking_finance","keywords":["banking","finance"]},
    {"label":"Investment Banker","sector_id":"banking_finance","keywords":["investment","banking"]},
    {"label":"Auditor","sector_id":"commerce_accounting","keywords":["audit","compliance"]},
    {"label":"Chartered Accountant","sector_id":"commerce_accounting","keywords":["ca","accounting","tax"]},

    {"label":"Business Manager","sector_id":"business_management","keywords":["management","business"]},
    {"label":"Operations Manager","sector_id":"business_management","keywords":["operations","management"]},
    {"label":"HR Manager","sector_id":"business_management","keywords":["human resources","hr"]},
    {"label":"Marketing Manager","sector_id":"business_management","keywords":["marketing","brand"]},
    {"label":"Digital Marketing Specialist","sector_id":"retail_ecommerce","keywords":["digital marketing","seo","social media"]},
    {"label":"SEO Analyst","sector_id":"retail_ecommerce","keywords":["seo","search"]},
    {"label":"Sales Manager","sector_id":"business_management","keywords":["sales","business development"]},
    {"label":"Entrepreneur","sector_id":"entrepreneurship","keywords":["startup","founder","business"]},

    {"label":"Lawyer","sector_id":"law","keywords":["legal","advocate","law"]},
    {"label":"Legal Advisor","sector_id":"law","keywords":["legal","compliance"]},
    {"label":"Teacher","sector_id":"education","keywords":["teaching","education","school"]},
    {"label":"Professor","sector_id":"education","keywords":["higher education","lecturer"]},
    {"label":"Counsellor","sector_id":"education","keywords":["guidance","counselling"]},
    {"label":"Research Scientist","sector_id":"research_development","keywords":["research","science"]},
    {"label":"Scientist","sector_id":"research_development","keywords":["research","lab"]},

    {"label":"Architect","sector_id":"construction","keywords":["architecture","design","building"]},
    {"label":"Interior Designer","sector_id":"arts_design","keywords":["interior","design"]},
    {"label":"Journalist","sector_id":"media","keywords":["media","news","reporting"]},
    {"label":"Content Writer","sector_id":"media","keywords":["writing","content"]},
    {"label":"Animator","sector_id":"arts_design","keywords":["animation","motion"]},
    {"label":"Video Editor","sector_id":"media","keywords":["video","editing"]},

    {"label":"Government Officer","sector_id":"government","keywords":["public service","government","administration"]},
    {"label":"Civil Services Officer","sector_id":"government","keywords":["upsc","civil services"]},
    {"label":"Police Officer","sector_id":"defence_security","keywords":["police","law enforcement"]},
    {"label":"Defence Officer","sector_id":"defence_security","keywords":["defence","armed forces"]},

    {"label":"Hotel Manager","sector_id":"hospitality","keywords":["hotel","hospitality"]},
    {"label":"Chef","sector_id":"hospitality","keywords":["culinary","kitchen"]},
    {"label":"Travel Consultant","sector_id":"hospitality","keywords":["travel","tourism"]},

    {"label":"Supply Chain Manager","sector_id":"logistics","keywords":["supply chain","logistics"]},
    {"label":"Logistics Coordinator","sector_id":"logistics","keywords":["logistics","transport"]},
    {"label":"Pilot","sector_id":"transportation_aviation","keywords":["aviation","flight"]},
    {"label":"Astronaut","sector_id":"aerospace","keywords":["space","nasa","isro","astronaut"]},
    {"label":"Space Scientist","sector_id":"aerospace","keywords":["space","research"]},
    {"label":"Robotics Engineer","sector_id":"engineering_core","keywords":["robotics","automation"]},
    {"label":"Doctor","sector_id":"healthcare","keywords":["physician","medicine","mbbs"]},
    {"label":"Research Scientist","sector_id":"research_development","keywords":["research","science"]},
    {"label":"Chartered Accountant","sector_id":"commerce_accounting","keywords":["ca","accounting","tax"]},
    {"label":"Lawyer","sector_id":"law","keywords":["legal","advocate","law"]},
    {"label":"Architect","sector_id":"construction","keywords":["architecture","design","building"]},
    {"label":"Teacher","sector_id":"education","keywords":["teaching","education","school"]},
    {"label":"Product Manager","sector_id":"business_management","keywords":["product","roadmap","strategy"]},
    {"label":"Entrepreneur","sector_id":"entrepreneurship","keywords":["startup","founder","business"]},
    {"label":"Environmental Scientist","sector_id":"environment","keywords":["environment","sustainability"]},
    {"label":"Airport Operations Manager","sector_id":"transportation_aviation","keywords":["airport","aviation"]},

    {"label":"Agricultural Officer","sector_id":"agriculture","keywords":["agriculture","farming"]},
    {"label":"Food Technologist","sector_id":"food_processing","keywords":["food","processing"]},
    {"label":"Environmental Scientist","sector_id":"environment","keywords":["environment","sustainability"]},
    {"label":"Social Worker","sector_id":"social_work","keywords":["social work","community"]},
    {"label":"Psychologist","sector_id":"healthcare","keywords":["psychology","mental health"]},
    {"label":"Data Engineer","sector_id":"information_technology","keywords":["data pipelines","etl"]},
    {"label":"Blockchain Developer","sector_id":"information_technology","keywords":["blockchain","web3"]},
    {"label":"Game Developer","sector_id":"information_technology","keywords":["games","unity"]},
    {"label":"Technical Writer","sector_id":"media","keywords":["documentation","writing"]},
]
CAREER_SECTOR_MAP: dict[str, str] = {item["label"]: item["sector_id"] for item in CAREER_CATALOG}
# Keep dataset careers mapped too
CAREER_SECTOR_MAP.update({
    "AI Researcher": "information_technology",
    "Backend Developer": "information_technology",
    "Business Analyst": "business_management",
    "Business Manager": "business_management",
    "Cybersecurity Analyst": "information_technology",
    "Data Analyst": "information_technology",
    "Data Scientist": "information_technology",
    "Deep Learning Engineer": "information_technology",
    "Digital Marketing Specialist": "retail_ecommerce",
    "Ethical Hacker": "information_technology",
    "Frontend Developer": "information_technology",
    "Full Stack Developer": "information_technology",
    "Graphic Designer": "arts_design",
    "Machine Learning Engineer": "information_technology",
    "Marketing Executive": "business_management",
    "Operations Manager": "business_management",
    "Product Designer": "arts_design",
    "Project Manager": "business_management",
    "SEO Analyst": "retail_ecommerce",
    "Security Engineer": "information_technology",
    "Software Engineer": "information_technology",
    "UI/UX Designer": "arts_design",
})



def sector_by_id(sector_id: str | None) -> dict[str, Any] | None:
    if not sector_id:
        return None
    resolved = resolve_sector_id(sector_id)
    if not resolved:
        return None
    return next((sector for sector in SECTORS if sector["id"] == resolved), None)


def sector_label(sector_id: str | None) -> str | None:
    sector = sector_by_id(sector_id)
    return sector["label"] if sector else None


def sector_for_career(career: str) -> str | None:
    return CAREER_SECTOR_MAP.get(career)


def _career_catalog_items() -> list[dict[str, Any]]:
    dataset = set(career_names())
    items: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in CAREER_CATALOG:
        label = str(item["label"]).strip()
        key = label.casefold()
        if not label or key in seen:
            continue
        seen.add(key)
        sector = sector_by_id(item.get("sector_id"))
        items.append({
            "label": label,
            "value": label,
            "sector_id": item.get("sector_id"),
            "sector": sector["label"] if sector else "Other / Interdisciplinary",
            "keywords": list(item.get("keywords", [])),
            "dataset_backed": label in dataset,
        })
    # ensure all dataset careers appear even if not in curated catalog
    for name in career_names():
        key = name.casefold()
        if key in seen:
            continue
        sector_id = CAREER_SECTOR_MAP.get(name)
        sector = sector_by_id(sector_id)
        items.append({
            "label": name,
            "value": name,
            "sector_id": sector_id,
            "sector": sector["label"] if sector else "Other / Interdisciplinary",
            "keywords": [],
            "dataset_backed": True,
        })
    items.sort(key=lambda x: (str(x["sector"]).casefold(), str(x["label"]).casefold()))
    return items


def profile_options() -> dict[str, Any]:
    dataset_careers = career_names()
    catalog_items = _career_catalog_items()
    sector_careers: dict[str, dict[str, Any]] = {}
    for sector in SECTORS:
        mapped_catalog = [item["label"] for item in catalog_items if item["sector_id"] == sector["id"]]
        mapped_dataset = [career for career in dataset_careers if CAREER_SECTOR_MAP.get(career) == sector["id"]]
        suggested = list(dict.fromkeys([*mapped_catalog, *sector["roles"]]))
        sector_careers[sector["id"]] = {
            "catalog_careers": mapped_catalog,
            "dataset_careers": mapped_dataset,
            "suggested_roles": suggested,
            "note": (
                "All listed careers can be selected. Dataset-backed careers get full skill-gap/pathway analysis; "
                "other listed roles and custom typed entries are user interests/targets and are handled honestly when analysis is unavailable."
            ),
        }
    return {
        "sectors": SECTORS,
        "sector_aliases": SECTOR_ALIASES,
        "dataset_interests_by_sector": {sector["id"]: sector["dataset_interests"] for sector in SECTORS},
        "sector_careers": sector_careers,
        "career_catalog": catalog_items,
        "career_sources": {
            "dataset_careers": dataset_careers,
            "catalog_careers": [item["label"] for item in catalog_items],
            "suggested_roles": "Sector-specific role suggestions; selectable as career targets.",
            "custom_entries": "Typed custom career targets are saved as user-entered targets.",
        },
        "education_levels": EDUCATION_LEVELS,
        "degree_types": DEGREE_TYPES,
        "specializations_by_sector": {sector["id"]: sector["specializations"] for sector in SECTORS},
        "roles_by_sector": {sector["id"]: sector["roles"] for sector in SECTORS},
        "skills_by_sector": {sector["id"]: sector["skills"] for sector in SECTORS},
        "technical_skills": sorted(set(TECHNICAL_SKILLS)),
        "soft_skills": sorted(set(SOFT_SKILLS)),
        "professional_skills": sorted(set(PROFESSIONAL_SKILLS)),
        "languages": LANGUAGES,
        "certifications": sorted(set(CERTIFICATIONS)),
        "employment_statuses": EMPLOYMENT_STATUSES,
        "employment_types": EMPLOYMENT_TYPES,
        "career_levels": CAREER_LEVELS,
        "mobility_goals": MOBILITY_GOALS,
        "gender_options": GENDER_OPTIONS,
        "learning_modes": LEARNING_MODES,
        "course_preferences": COURSE_PREFERENCES,
        "budget_periods": BUDGET_PERIODS,
        "budget_bands": BUDGET_BANDS,
        "learning_durations": LEARNING_DURATIONS,
        "careers": [item["label"] for item in catalog_items],
        "dataset_careers": dataset_careers,
        "notes": [
            "The career catalog includes cross-domain careers for all major education and industry backgrounds.",
            "Target Career is not restricted by selected sector or education stream; sector is used as a preference.",
            "Dataset-backed careers receive full eligibility/skill-gap/pathway analysis. Other selected careers are saved honestly without fabricated requirements.",
        ],
    }
