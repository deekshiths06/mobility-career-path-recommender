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
  const [catalog, setCatalog] = useState([]);
  const [datasetCareers, setDatasetCareers] = useState([]);
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    let active = true;
    api.getCareers()
      .then((data) => {
        if (!active) return;
        setCareers(Array.isArray(data?.careers) ? data.careers : []);
        setCatalog(Array.isArray(data?.career_catalog) ? data.career_catalog : []);
        setDatasetCareers(Array.isArray(data?.dataset_careers) ? data.dataset_careers : []);
      })
      .catch((err) => { if (active) setError(err.message || 'Unable to load careers.'); })
      .finally(() => { if (active) setLoading(false); });
    return () => { active = false; };
  }, []);

  const items = useMemo(() => {
    if (catalog.length) return catalog.map((item) => ({
      label: item.label || item.value || '',
      sector: item.sector || 'Other / Interdisciplinary',
      dataset_backed: Boolean(item.dataset_backed),
      keywords: Array.isArray(item.keywords) ? item.keywords : [],
    }));
    return careers.map((name) => ({ label: name, sector: 'Career', dataset_backed: datasetCareers.includes(name), keywords: [] }));
  }, [catalog, careers, datasetCareers]);

  const filtered = useMemo(() => {
    const term = query.trim().toLowerCase();
    if (!term) return items;
    return items.filter((item) => {
      const hay = [item.label, item.sector, ...(item.keywords || [])].join(' ').toLowerCase();
      return hay.includes(term);
    });
  }, [items, query]);

  const grouped = useMemo(() => {
    const map = new Map();
    filtered.forEach((item) => {
      const key = item.sector || 'Other / Interdisciplinary';
      if (!map.has(key)) map.set(key, []);
      map.get(key).push(item);
    });
    return [...map.entries()].sort((a,b) => a[0].localeCompare(b[0]));
  }, [filtered]);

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
              <p className="catalog-count">{filtered.length} career{filtered.length === 1 ? '' : 's'} available. Dataset-backed careers support full analysis; others can still be selected as targets.</p>
            )}
            {!loading && !error && grouped.map(([sector, sectorItems]) => (
              <div key={sector} style={{ marginTop: '1rem' }}>
                <h3 style={{ marginBottom: '.5rem' }}>{sector}</h3>
                <div className="catalog-grid">
                  {sectorItems.map((item) => (
                    <div className="catalog-item" key={`${sector}-${item.label}`} title={item.dataset_backed ? 'Dataset-backed career' : 'Selectable career target'}>
                      <Icon name="briefcase" size={18} />
                      <span>{item.label}</span>
                      {item.dataset_backed && <small style={{ marginLeft: 'auto', opacity: 0.75 }}>Dataset</small>}
                    </div>
                  ))}
                </div>
              </div>
            ))}
            {!loading && !error && filtered.length === 0 && (
              <p className="empty-note">No careers match “{query}”.</p>
            )}
          </div>
        </div>
      </section>
    </div>
  );
}
