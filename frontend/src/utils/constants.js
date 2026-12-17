export const USER_TYPES = ['Student', 'Employee'];

export const GENDERS = ['Female', 'Male', 'Other'];
export const LOCATIONS = ['Amalapuram', 'Bangalore', 'Chennai', 'Delhi', 'Hyderabad', 'Mumbai', 'Pune', 'Vizag'];
export const QUALIFICATIONS = ['10th', '12th', 'B.Sc', 'B.Tech', 'M.Sc', 'M.Tech', 'MBA', 'MCA'];
export const STREAMS = ['BBA', 'CSE', 'Civil', 'Commerce', 'ECE', 'EEE', 'IT', 'Mechanical'];
export const ACADEMIC_LEVELS = ['Graduate', 'Student', 'Working Professional'];
export const TECHNICAL_SKILLS = ['C++', 'Data Analysis', 'HTML/CSS', 'Java', 'JavaScript', 'Node.js', 'Python', 'React', 'SQL'];
export const SOFT_SKILLS = ['Communication', 'Creativity', 'Leadership', 'Problem Solving', 'Teamwork', 'Time Management'];
export const LANGUAGES = ['English', 'Hindi', 'Kannada', 'Marathi', 'Tamil', 'Telugu'];
export const CERTIFICATIONS = [
  'AWS', 'Azure', 'GCP', 'Data Science', 'Full Stack Development', 'Machine Learning', 'Python',
  'CompTIA IT Fundamentals', 'CompTIA Security+', 'Google Analytics', 'Google Data Analytics',
  'Salesforce Certified Administrator', 'SHRM-CP', 'HRCI aPHR', 'CFA Investment Foundations',
  'PRINCE2', 'PMP', 'Professional Scrum Master I', 'ITIL', 'AHIMA Certification', 'HFMA Certification',
];
export const INTERESTS = ['AI/ML', 'Cybersecurity', 'Data Science', 'Design', 'Management', 'Marketing', 'Software Development'];
export const WORK_STYLES = ['Field Work', 'Hybrid', 'Office', 'Remote'];
export const WORK_TYPES = ['Analytical', 'Creative', 'Social', 'Technical'];
export const PAST_EXPERIENCES = ['Freelance Project', 'Internship at XYZ', 'Part-time Job', 'Research Assistant', 'Startup Experience'];
export const ACHIEVEMENTS = ['Awarded Best Project', 'Employee of the Month', 'Hackathon Winner', 'Published Paper', 'Top Performer'];
export const SKILLS_GAINED = ['Data Analysis', 'Leadership', 'Problem Solving', 'Programming', 'Project Management', 'Teamwork'];

export const PROFILE_STORAGE_KEY = 'career-mobility-profile';
export const RECOMMENDATION_STORAGE_KEY = 'career-mobility-recommendation';
export const RECOMMENDATION_PROFILE_KEY = 'career-mobility-recommendation-profile';
export const RECOMMENDATION_DATE_KEY = 'career-mobility-recommendation-date';
export const AUTH_STORAGE_KEY = 'career-mobility-auth';
export const ACTIVITIES_STORAGE_KEY = 'career-mobility-learning-activities';
export const ACTIVITIES_EVENT = 'career-mobility:activities';
export const LEARNING_STATUSES = ['Not Started', 'In Progress', 'Completed'];
export const UNAUTHORIZED_EVENT = 'career-mobility:unauthorized';
export const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
export const ROLE_ROUTES = { Student: '/student', Employee: '/employee' };

export const PROFILE_VERSION = 2;
export const COUNTRY = 'India';
export const OTHER_OPTION = 'Other / Not listed';

export const BUDGET_BANDS = [
  'Free learning only (₹0)',
  'Below ₹1,000',
  '₹1,000–₹5,000',
  '₹5,000–₹10,000',
  '₹10,000–₹25,000',
  '₹25,000–₹50,000',
  'Above ₹50,000',
  'Custom budget',
];

export const SECTORS = [
  'IT and Software',
  'Engineering and Technology',
  'Healthcare and Medicine',
  'Pharmacy',
  'Biotechnology and Life Sciences',
  'Education and Teaching',
  'Research and Development',
  'Banking and Finance',
  'Commerce and Accounting',
  'Business and Management',
  'Government and Public Services',
  'Agriculture and Agritech',
  'Manufacturing and Production',
  'Construction and Infrastructure',
  'Law and Legal Services',
  'Media and Journalism',
  'Arts and Design',
  'Fashion and Textiles',
  'Hospitality and Tourism',
  'Retail and E-commerce',
  'Logistics and Supply Chain',
  'Transportation and Aviation',
  'Telecommunications',
  'Energy and Power',
  'Environment and Sustainability',
  'Social Work and NGOs',
  'Sports and Fitness',
  'Defence and Security',
  'Real Estate',
  'Automobile Industry',
  'Food Processing',
  'Mining and Minerals',
  'Aerospace',
  'Consulting and Professional Services',
  'Entrepreneurship and Startups',
  'Other / Interdisciplinary',
];

export const PROFESSIONAL_SKILLS = [
  'Project Management', 'Client Management', 'Documentation', 'Leadership', 'Marketing',
  'Negotiation', 'Operations Management', 'Presentation', 'Research Methods', 'Team Leadership',
];

export const LEARNING_DURATIONS = [
  'Less than 1 month',
  '1–3 months',
  '3–6 months',
  '6–12 months',
  'More than 1 year',
  'Flexible / Self-paced',
];

export const INDIAN_STATES = [
  'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh', 'Goa', 'Gujarat',
  'Haryana', 'Himachal Pradesh', 'Jharkhand', 'Karnataka', 'Kerala', 'Madhya Pradesh',
  'Maharashtra', 'Manipur', 'Meghalaya', 'Mizoram', 'Nagaland', 'Odisha', 'Punjab', 'Rajasthan',
  'Sikkim', 'Tamil Nadu', 'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal',
  'Andaman and Nicobar Islands', 'Chandigarh', 'Dadra and Nagar Haveli and Daman and Diu',
  'Delhi', 'Jammu and Kashmir', 'Ladakh', 'Lakshadweep', 'Puducherry',
];

export const EDUCATION_LEVELS = [
  'School education',
  'Higher secondary / PUC / Intermediate',
  'Diploma',
  'ITI / Vocational education',
  'Undergraduate',
  'Postgraduate',
  'Doctoral / PhD',
  'Other qualification',
];

export const BOARDS = ['CBSE', 'ICSE', 'State Board', 'IB', 'Cambridge', OTHER_OPTION];
export const CLASS_GRADES = ['5th', '6th', '7th', '8th', '9th', '10th', '11th', '12th'];
export const COMPLETION_STATUSES = ['Pursuing', 'Completed', 'Discontinued', 'Repeater', 'Submitted', 'Other'];
export const GRADE_SCALES = ['CGPA (10)', 'CGPA (4)', 'Percentage', 'Grade', 'Not applicable'];
export const CURRENT_YEARS = ['1st year', '2nd year', '3rd year', '4th year', 'Final year', 'Not applicable'];
export const EMPLOYMENT_STATUSES = [
  'Employed full-time', 'Employed part-time', 'Contract / freelance', 'Self-employed',
  'Unemployed / seeking work', 'Student', 'Career break', 'Retired', OTHER_OPTION,
];
export const EMPLOYMENT_TYPES = [
  'Full-time', 'Part-time', 'Contract', 'Internship', 'Freelance / gig', 'Self-employed',
  'Apprenticeship', OTHER_OPTION,
];
export const CAREER_LEVELS = [
  'Student / Entry level', 'Junior', 'Mid-level', 'Senior', 'Team lead / Manager',
  'Director / Head', 'Executive / Founder', OTHER_OPTION,
];
export const MOBILITY_GOALS = [
  'Promotion', 'Role transition', 'Specialization', 'Reskilling', 'Industry change',
  'Higher education', 'Entrepreneurship', 'Return to work', OTHER_OPTION,
];
export const HIGHER_EDUCATION_INTERESTS = ['Yes, immediately', 'Yes, in future', 'Not interested', 'Exploring options'];
export const JOB_INTERNSHIP_PREFERENCES = ['Internship', 'Entry-level job', 'Apprenticeship', 'Freelance project', 'Not sure'];
export const COURSE_PREFERENCES = ['Free courses only', 'Paid courses only', 'Both free and paid courses'];
export const LEARNING_MODES = ['Online', 'Classroom', 'Hybrid'];

export const GENDER_OPTIONS = ['Female', 'Male', 'Non-binary', 'Prefer not to say', OTHER_OPTION];
export const BUDGET_PERIODS = ['One-time', 'Monthly', 'Quarterly', 'Half-yearly', 'Yearly'];
export const CAREER_PATHS = [
  'AI Researcher',
  'Backend Developer',
  'Business Analyst',
  'Business Manager',
  'Cybersecurity Analyst',
  'Data Analyst',
  'Data Scientist',
  'Deep Learning Engineer',
  'Digital Marketing Specialist',
  'Ethical Hacker',
  'Frontend Developer',
  'Full Stack Developer',
  'Graphic Designer',
  'Machine Learning Engineer',
  'Marketing Executive',
  'Operations Manager',
  'Product Designer',
  'Project Manager',
  'SEO Analyst',
  'Security Engineer',
  'Software Engineer',
  'UI/UX Designer',
];

export const DEGREE_TYPES = {
  humanities: ['BA', 'MA', 'MSW', 'BEd', 'MEd', 'LLB', 'LLM', 'BFA', 'MFA'],
  science: ['BSc', 'MSc', 'BTech', 'MTech', 'BE', 'ME', 'BPharm', 'MPharm', 'MBBS', 'BAMS', 'BHMS'],
  commerce: ['BCom', 'MCom', 'MBA', 'BBA', 'BCA', 'MCA'],
  vocational: ['Diploma', 'ITI', 'BVoc', 'Vocational certificate'],
  creative: ['BDes', 'MDes', 'BFA', 'MFA'],
  other: [OTHER_OPTION],
};

export const ACADEMIC_STREAMS = ['General', 'Science', 'Commerce', 'Arts / Humanities', 'Vocational', 'Computer Science', 'Engineering', 'Management', OTHER_OPTION];
export const SUBJECTS_OF_INTEREST = ['Mathematics', 'Science', 'English', 'History', 'Geography', 'Economics', 'Commerce', 'Computer Science', 'Art', 'Physical Education', 'Physics', 'Chemistry', 'Biology', 'Accountancy', 'Business Studies', 'Political Science', 'Psychology', 'Fine Arts'];
export const DIPLOMA_DISCIPLINES = ['Engineering', 'Pharmacy', 'Nursing', 'Management', 'Computer Applications', 'Design', 'Hotel Management', 'Agriculture', 'Industrial Electronics', 'Civil Engineering', 'Mechanical Engineering', 'Electrical Engineering', OTHER_OPTION];
export const ITI_TRADES = ['Electrician', 'Fitter', 'Welder', 'Machinist', 'Mechanic', 'Plumber', 'Carpenter', 'Hairdresser', 'Nursing Assistant', 'Computer Operator', 'Agricultural Worker', OTHER_OPTION];
export const CERTIFICATION_NAMES = ['NCVT Certificate', 'State Certificate', 'Skill India Certificate', OTHER_OPTION];
export const LOCATION_LEVELS = ['states', 'districts', 'cities'];
