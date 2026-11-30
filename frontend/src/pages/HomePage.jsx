import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import Icon from '../components/Icon';
import LoadingState from '../components/LoadingState';
import RemoteImage from '../components/RemoteImage';
import StatusBanner from '../components/StatusBanner';
import { api } from '../services/api';

const IMAGES = {
  hero: '/images/career-hero.jpg',
  student: '/images/career-students.jpg',
  employee: '/images/career-professionals.jpg',
  training: '/images/career-training.jpg',
};

const features = [
  {
    title: 'Career guidance built around you',
    text: 'Explore career directions shaped by your education, work background, skills, and interests.',
    icon: 'sparkles',
  },
  {
    title: 'Clear fit checks',
    text: 'See what matches your profile and which details to review before you apply or prepare.',
    icon: 'shield-check',
  },
  {
    title: 'A practical career route',
    text: 'Move from where you are now to your chosen target with clear next steps.',
    icon: 'route',
  },
  {
    title: 'Skill gap clarity',
    text: 'Understand which skills you already have and which ones to develop next.',
    icon: 'puzzle',
  },
  {
    title: 'Learning that fits your goal',
    text: 'Find courses and certification areas that can help you prepare for the role you want.',
    icon: 'book-open',
  },
  {
    title: 'Budget-aware planning',
    text: 'Plan your next steps with course and training prices shown only when they are available.',
    icon: 'wallet',
  },
];

const workflowSteps = [
  { title: 'Share your profile', text: 'Tell us about your education or work background, skills, interests, target career, and learning budget.' },
  { title: 'Review your fit', text: 'Compare your profile with what the career commonly looks for and see where you already match.' },
  { title: 'Follow your route', text: 'Get a clear route to your target and a focused list of skills to develop along the way.' },
  { title: 'Plan your learning', text: 'Explore relevant courses and training options that fit your goal and budget.' },
];

const contributions = [
  {
    title: 'Guidance you can understand',
    icon: 'sparkles',
    text: 'Recommendations explain what in your profile aligns with the career you chose and what to work on next. They are guidance, not a promise of a job, admission, promotion, or salary.',
    points: ['Plain-language explanations', 'No guaranteed outcomes', 'Clear next steps'],
  },
  {
    title: 'Career insight',
    icon: 'route',
    text: 'See how your current education or role connects to a target career, which skills matter, and where a direct move or a gradual route makes sense.',
    points: ['Career routes', 'Skill coverage', 'Focus areas'],
  },
  {
    title: 'Learning planning',
    icon: 'wallet',
    text: 'Course details, certification areas, and training progress are summarized so you can decide what is worth your time and budget.',
    points: ['Relevant courses', 'Budget-aware choices', 'Saved learning progress'],
  },
];

const processSteps = [
  { title: 'Create or Skip Account', text: 'Register to save your results, or try a guest profile without signing up.', icon: 'user' },
  { title: 'Build Profile', text: 'Add education, experience, skills, interests, goals, and learning budget.', icon: 'clipboard' },
  { title: 'Select Target Career', text: 'Choose the career role you want to explore or transition into.', icon: 'target' },
  { title: 'Check Eligibility', text: 'Review how your profile aligns with the target career requirements.', icon: 'shield-check' },
  { title: 'Discover Career Pathway', text: 'Follow the recommended pathway from your current stage to the target role.', icon: 'route' },
  { title: 'Identify Skill Gaps', text: 'See existing strengths and missing skills for your target career.', icon: 'puzzle' },
  { title: 'Get Learning Recommendations', text: 'Use learning and training insights to plan your next development steps.', icon: 'book-open' },
];

const useCases = [
  {
    type: 'Student',
    eyebrow: 'Benefits for students',
    title: 'Prepare for the right career path early',
    text: 'Students can use the platform to connect education, projects, internships, and interests to a target career. The system helps identify readiness, missing skills, and learning focus areas before entering the workforce.',
    points: ['Education and academic profile', 'Career readiness and eligibility checks', 'Skills and certifications to develop'],
    icon: 'graduation-cap',
    image: IMAGES.student,
    imageAlt: 'Indian college students studying and working on laptops together',
  },
  {
    type: 'Employee',
    eyebrow: 'Benefits for employees',
    title: 'Plan a confident career transition',
    text: 'Employees can use the platform to evaluate internal mobility or career transitions. By using current experience and skills, the system highlights eligibility, pathway steps, and development opportunities for the target role.',
    points: ['Current employment and experience', 'Target role eligibility and pathway', 'Skill gaps and training opportunities'],
    icon: 'briefcase',
    image: IMAGES.employee,
    imageAlt: 'Indian professionals collaborating in a modern corporate office',
  },
];

export default function HomePage() {
  const [health, setHealth] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    let active = true;
    api.getHealth()
      .then((data) => { if (active) setHealth(data); })
      .catch((err) => { if (active) setError(err.message || 'We could not check platform status.'); })
      .finally(() => { if (active) setLoading(false); });
    return () => { active = false; };
  }, []);

  return (
    <div className="page public-home">
      <section className="hero-section" id="home">
        <div className="container hero-grid">
          <div className="hero-copy">
            <span className="hero-pill"><Icon name="sparkles" size={16} /> Intelligent career mobility</span>
            <h1 className="hero-title">Build Your Future. <span>Discover Your Career Path.</span></h1>
            <p className="hero-lead">
              The Intelligent Career Mobility &amp; Skill Development System helps Indian students and employees
              identify career opportunities, check eligibility, discover career pathways, and develop the skills needed
              for their target roles.
            </p>
            <div className="hero-actions">
              <Link to="/register" className="btn btn-primary btn-lg">Get Started <Icon name="arrow-right" size={18} /></Link>
              <Link to="/quick-profile" className="btn btn-outline-light btn-lg"><Icon name="clipboard" size={17} /> Try without an account</Link>
              <Link to="/login" className="text-link hero-login-link">Login</Link>
            </div>
            <p className="hero-helper">
              Built for Indian education and employment journeys. <Link to="/#how-it-works">See how it works</Link>
            </p>
            <div className="hero-proof">
              <span className="proof-item"><Icon name="graduation-cap" size={17} /> Students &amp; employees</span>
              <span className="proof-item"><Icon name="shield-check" size={17} /> Explainable eligibility</span>
              <span className="proof-item"><Icon name="route" size={17} /> Practical next steps</span>
            </div>
            <div className="hero-meta">
              {loading && <LoadingState label="Checking platform status..." />}
              {!loading && error && (
                <StatusBanner
                  type="warning"
                  title="Platform status unavailable"
                  message={`${error} You can still explore the platform and try again later.`}
                />
              )}
              {!loading && !error && health && (
                <span className="api-chip">
                  <span className="status-dot" aria-hidden="true" />
                  Platform online
                </span>
              )}
            </div>
          </div>

          <div className="hero-visual">
            <div className="hero-visual-frame">
              <RemoteImage
                className="hero-photo"
                src={IMAGES.hero}
                fallback={IMAGES.employee}
                alt="Indian professionals collaborating in a modern corporate office"
                loading="eager"
              />
              <div className="hero-floating">
                <span className="hero-floating-icon"><Icon name="route" size={22} /></span>
                <div>
                  <strong>Your path, visualized</strong>
                  <p>From current skills to target career</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="section audience-strip" aria-label="Platform highlights">
        <div className="container audience-grid">
          <div className="audience-item">
            <span className="audience-icon"><Icon name="graduation-cap" size={22} /></span>
            <div><strong>For Indian students</strong><p>Plan academic and career choices with clear readiness and skill insights.</p></div>
          </div>
          <div className="audience-item">
            <span className="audience-icon"><Icon name="briefcase" size={22} /></span>
            <div><strong>For Indian employees</strong><p>Explore role transitions and internal mobility with practical guidance.</p></div>
          </div>
          <div className="audience-item">
            <span className="audience-icon"><Icon name="shield-check" size={22} /></span>
            <div><strong>Evidence-led guidance</strong><p>Recommendations are generated from the existing project services and data.</p></div>
          </div>
        </div>
      </section>

      <section className="section features-section" id="features">
        <div className="container">
          <div className="section-head">
            <p className="eyebrow">Platform capabilities</p>
            <h2>Everything you need to plan the next move</h2>
            <p className="lead">One connected workspace for career discovery, eligibility checks, pathway planning, and practical skill building.</p>
          </div>
          <div className="feature-grid">
            {features.map((feature) => (
              <article key={feature.title} className="card feature-card">
                <span className="feature-icon"><Icon name={feature.icon} size={26} /></span>
                <h3>{feature.title}</h3>
                <p>{feature.text}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="section process-section" id="how-it-works">
        <div className="container">
          <div className="section-head">
            <p className="eyebrow">How it works</p>
            <h2>A clear path from profile to career plan</h2>
            <p className="lead">Follow a guided process powered by the existing recommendation, eligibility, pathway, and learning services.</p>
          </div>
          <div className="process-grid process-grid-7">
            {processSteps.map((step, index) => (
              <article key={step.title} className="process-step">
                <div className="step-top">
                  <span className="step-number">0{index + 1}</span>
                  <span className="step-icon"><Icon name={step.icon} size={21} /></span>
                </div>
                <h3>{step.title}</h3>
                <p>{step.text}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="section" id="recommendation-system">
        <div className="container">
          <div className="section-head">
            <p className="eyebrow">Your career plan</p>
            <h2>How your career plan is built</h2>
            <p className="lead">A simple flow from your details to a practical career plan.</p>
          </div>
          <div className="workflow-list">
            {workflowSteps.map((step, index) => (
              <article key={step.title} className="workflow-item">
                <span className="workflow-index">{String(index + 1).padStart(2, '0')}</span>
                <div>
                  <strong>{step.title}</strong>
                  <p>{step.text}</p>
                </div>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="section" id="contributions">
        <div className="container">
          <div className="section-head">
            <p className="eyebrow">What you get</p>
            <h2>The disciplines behind the guidance</h2>
            <p className="lead">The platform keeps each contribution explainable so you can see how a suggestion was formed.</p>
          </div>
          <div className="contribution-grid">
            {contributions.map((item) => (
              <article key={item.title} className="card contribution-card">
                <span className="feature-icon"><Icon name={item.icon} size={24} /></span>
                <h3>{item.title}</h3>
                <p>{item.text}</p>
                <ul className="contribution-list">
                  {item.points.map((point) => (
                    <li key={point}><Icon name="check-circle" size={16} /> {point}</li>
                  ))}
                </ul>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="section use-cases-section" id="about">
        <div className="container">
          <div className="section-head">
            <p className="eyebrow">About the platform</p>
            <h2>Designed for Indian students and employees</h2>
            <p className="lead">The same intelligent system supports both early career planning and professional career mobility.</p>
          </div>
          <div className="use-case-grid">
            {useCases.map((item) => (
              <article key={item.type} className="use-case-card">
                <div className="use-case-image">
                  <RemoteImage src={item.image} fallback={IMAGES.training} alt={item.imageAlt} />
                </div>
                <div className="use-case-body">
                  <span className="use-case-icon"><Icon name={item.icon} size={22} /></span>
                  <p className="eyebrow">{item.eyebrow}</p>
                  <h3>{item.title}</h3>
                  <p>{item.text}</p>
                  <ul>
                    {item.points.map((point) => (
                      <li key={point}><Icon name="check" size={16} /> {point}</li>
                    ))}
                  </ul>
                  <Link to="/quick-profile" className="text-link">Try a guest profile <Icon name="arrow-right" size={16} /></Link>
                </div>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="section training-highlight" aria-label="Training and mentorship">
        <div className="container about-grid">
          <div className="about-panel">
            <p className="eyebrow">Skill development</p>
            <h2>Build skills with focused guidance</h2>
            <p className="lead">
              After identifying career pathways and skill gaps, the platform highlights learning recommendations and training
              priorities so users can take practical next steps.
            </p>
            <ul className="about-list">
              <li><Icon name="book-open" size={18} /> Personalized learning recommendations based on your target career.</li>
              <li><Icon name="puzzle" size={18} /> Clear visibility into existing and missing skills.</li>
              <li><Icon name="wallet" size={18} /> Training and budget insights from available project data.</li>
            </ul>
            <div className="about-actions">
              <Link to="/register" className="btn btn-primary">Create your account</Link>
              <Link to="/quick-profile" className="btn btn-outline-light">Try guest profile</Link>
              <Link to="/login" className="text-link">Login</Link>
            </div>
          </div>
          <div className="use-case-card">
            <div className="use-case-image">
              <RemoteImage src={IMAGES.training} fallback={IMAGES.employee} alt="Indian mentor guiding students and professionals in a training session" />
            </div>
            <div className="use-case-body">
              <span className="use-case-icon"><Icon name="users" size={22} /></span>
              <p className="eyebrow">Mentorship and growth</p>
              <h3>Support for every career stage</h3>
              <p>From classroom preparation to corporate upskilling, the platform keeps recommendations grounded in real profile data.</p>
            </div>
          </div>
        </div>
      </section>

      <section className="section cta-section">
        <div className="container">
          <div className="cta-panel">
            <div>
              <p className="eyebrow">Your next step</p>
              <h2>Turn your profile into a career plan</h2>
              <p>Create an account to save your profile, or try a guest profile and view results immediately.</p>
            </div>
            <div className="cta-actions">
              <Link to="/register" className="btn btn-primary btn-lg">Create your account <Icon name="arrow-right" size={18} /></Link>
              <Link to="/login" className="btn btn-light btn-lg">Log in</Link>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
}
