import { useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import Icon from '../components/Icon';
import LoadingState from '../components/LoadingState';
import RemoteImage from '../components/RemoteImage';
import StatusBanner from '../components/StatusBanner';
import { api } from '../services/api';
import heroImage from '../assets/hero.png';

export default function CareersPage() {
  const [careers, setCareers] = useState([]);
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    let active = true;
    api.getCareers()
      .then((data) => { if (active) setCareers(Array.isArray(data?.careers) ? data.careers : []); })
      .catch((err) => { if (active) setError(err.message || 'Unable to load careers.'); })
      .finally(() => { if (active) setLoading(false); });
    return () => { active = false; };
  }, []);

  const filtered = useMemo(() => {
    const term = query.trim().toLowerCase();
    if (!term) return careers;
    return careers.filter((career) => String(career).toLowerCase().includes(term));
  }, [careers, query]);

  return (
    <div className="page careers-page">
      <section className="careers-hero">
        <div className="container careers-hero-grid">
          <div>
            <p className="eyebrow">Explore careers</p>
            <h1>Find the role you want to work toward</h1>
            <p className="lead">
              Choose a target role in your profile to see how it fits your background, what to learn next,
              and the skills to focus on.
            </p>
            <div className="hero-actions">
              <Link to="/register" className="btn btn-primary">Create your account <Icon name="arrow-right" size={17} /></Link>
              <Link to="/login" className="btn btn-outline-light">Log in</Link>
            </div>
          </div>
          <div className="careers-image-frame">
            <RemoteImage
              src="/images/training-indian.jpg"
              fallback={heroImage}
              alt="Indian professionals exploring career options in a training session"
            />
          </div>
        </div>
      </section>

      <section className="section">
        <div className="container narrow">
          <div className="card catalog-card">
            <label className="catalog-search" htmlFor="career-search">
              <Icon name="search" size={18} />
              <input
                id="career-search"
                type="search"
                placeholder="Search careers"
                value={query}
                onChange={(event) => setQuery(event.target.value)}
              />
            </label>
            {loading && <LoadingState label="Loading careers..." />}
            {!loading && error && <StatusBanner type="error" title="Catalog unavailable" message={error} />}
            {!loading && !error && (
              <p className="catalog-count">{filtered.length} career{filtered.length === 1 ? '' : 's'} available</p>
            )}
            {!loading && !error && (
              <div className="catalog-grid">
                {filtered.map((career) => (
                  <div className="catalog-item" key={career}>
                    <Icon name="briefcase" size={18} />
                    <span>{career}</span>
                  </div>
                ))}
              </div>
            )}
            {!loading && !error && filtered.length === 0 && (
              <p className="empty-note">No careers match “{query}”.</p>
            )}
          </div>
        </div>
      </section>
    </div>
  );
}
