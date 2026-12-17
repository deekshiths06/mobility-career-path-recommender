import Icon from '../Icon';
import {
  asArray,
  asObject,
  hasText,
  labelOf,
  safeUrl,
  textOr,
} from './dashboardUtils';
import {
  EmptyNote,
  ExternalLink,
  NoteList,
  Pill,
  SectionHeader,
} from './Shared';
import PathwayVisual from '../visuals/PathwayVisual';

function toneForStatus(status) {
  const value = textOr(status, '').toLowerCase();
  if (value.includes('verified') || value.includes('reported')) return 'success';
  if (value.includes('not reported') || value.includes('to develop')) return 'warning';
  if (value.includes('focus') || value.includes('pattern')) return 'blue';
  return 'neutral';
}

function uniqueText(items) {
  const seen = new Set();
  return items
    .filter(hasText)
    .filter((item) => {
      const key = item.toLowerCase();
      if (seen.has(key)) return false;
      seen.add(key);
      return true;
    });
}

function StageItems({ items, icon, empty }) {
  const rows = asArray(items)
    .map(asObject)
    .filter((item) => textOr(labelOf(item), null));

  if (!rows.length) return <p className="db-stage-empty">{empty}</p>;

  return (
    <ul className="db-stage-items">
      {rows.map((item, index) => {
        const label = textOr(labelOf(item));
        const status = textOr(item.status, null);
        const basis = textOr(item.basis, null);
        const detail = textOr(item.detail, null);
        const url = safeUrl(item.url);
        return (
          <li className="db-stage-item" key={`${label}-${index}`}>
            <span className="db-stage-item-icon"><Icon name={icon} size={14} /></span>
            <div>
              <div className="db-stage-item-head">
                <strong>{label}</strong>
                {status && <Pill tone={toneForStatus(status)}>{status}</Pill>}
              </div>
              {detail && <p>{detail}</p>}
              {basis && <small>{basis}</small>}
              {url && <ExternalLink href={url}>View source</ExternalLink>}
            </div>
          </li>
        );
      })}
    </ul>
  );
}

function StageCard({ stage }) {
  const readiness = textOr(stage.readiness, null);
  return (
    <li className={`db-stage db-stage-${textOr(stage.kind, 'default')}`}>
      <span className="db-stage-marker" aria-hidden="true">{stage.number}</span>
      <article className="db-card db-stage-card">
        <header className="db-card-head">
          <div className="db-card-title">
            <div>
              <p className="db-eyebrow">{textOr(stage.eyebrow, 'Career pathway')}</p>
              <h2>{textOr(stage.title, 'Next stage')}</h2>
            </div>
          </div>
          {readiness && <Pill tone="blue">{readiness}</Pill>}
        </header>
        <div className="db-card-body">
          <p className="db-stage-achieve">
            <strong>What to achieve:</strong> {textOr(stage.achieve, 'Continue toward your target career.')}
          </p>
          <div className="db-stage-detail-grid">
            <section>
              <h3><Icon name="puzzle" size={16} /> Skills</h3>
              <StageItems items={stage.skills} icon="check" empty="No separate skill list at this stage." />
            </section>
            <section>
              <h3><Icon name="book-open" size={16} /> Learning and certifications</h3>
              <StageItems items={stage.learning} icon="award" empty="No verified learning item to show at this stage." />
            </section>
            <section>
              <h3><Icon name="clipboard" size={16} /> Practical evidence</h3>
              <StageItems items={stage.practical} icon="briefcase" empty="No project or work evidence recorded." />
            </section>
          </div>
          <p className="db-stage-why">
            <Icon name="sparkles" size={16} />
            <span><strong>Why this stage:</strong> {textOr(stage.why, 'This stage follows the route built from your profile.')}</span>
          </p>
        </div>
      </article>
    </li>
  );
}

export default function PathwaySection({ recommendation }) {
  const pathway = asObject(recommendation.pathway);
  const startingPosition = asObject(pathway.starting_position);
  const target = textOr(pathway.target_career, 'Target career');
  const startingLabel = textOr(startingPosition.label, 'Your starting point');
  const nodes = asArray(pathway.path).filter(hasText);
  const intermediateCount = Math.max(0, nodes.length - 2);
  const routeNodes = uniqueText([startingLabel, ...nodes]);
  const stages = asArray(pathway.stages).map(asObject).filter((stage) => stage.title || stage.achieve);
  const routeAvailable = pathway.route_available !== false;
  const routeLabel = !routeAvailable
    ? 'Route unavailable'
    : nodes.length <= 1
      ? 'Preparation route'
      : `${intermediateCount} intermediate role${intermediateCount === 1 ? '' : 's'}`;

  return (
    <div className="db-section" id="pathway">
      <SectionHeader
        icon="route"
        eyebrow="Career pathway"
        title={target}
        description="A staged route from your current profile to the career you want to explore."
      >
        <Pill tone={routeAvailable ? 'blue' : 'warning'}>{routeLabel}</Pill>
      </SectionHeader>

      <section className="db-card db-pathway-hero">
        <header className="db-card-head">
          <div className="db-card-title">
            <span className="db-card-icon"><Icon name="route" size={19} /></span>
            <div>
              <p className="db-eyebrow">Your route</p>
              <h2>From {startingLabel} to {target}</h2>
            </div>
          </div>
        </header>
        <div className="db-card-body">
          <PathwayVisual recommendation={recommendation} />
          {routeAvailable && routeNodes.length ? (
            <div className="db-route-map">
              {routeNodes.map((node, index) => (
                <div className="db-route-flow" key={`${node}-${index}`}>
                  {index > 0 && <Icon name="arrow-right" size={18} />}
                  <div className={`db-route-node${index === 0 ? ' db-route-start' : ''}${node === target ? ' db-route-target' : ''}`}>
                    <small>{index === 0 ? 'Current stage' : node === target ? 'Target career' : 'Career step'}</small>
                    <strong>{node}</strong>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="db-route-unavailable">
              <Icon name="alert" size={18} />
              <p>
                A dataset-verified career transition route was not available. The plan below shows general preparation milestones for this target career (not guaranteed job transitions).
              </p>
            </div>
          )}
          <NoteList notes={pathway.notes} />
        </div>
      </section>

      {stages.length ? (
        <ol className="db-pathway-stages">
          {stages.map((stage, index) => (
            <StageCard stage={stage} key={`${textOr(stage.id, 'stage')}-${index}`} />
          ))}
        </ol>
      ) : (
        <EmptyNote>Your preparation stages will appear here once a target career is available.</EmptyNote>
      )}
    </div>
  );
}
