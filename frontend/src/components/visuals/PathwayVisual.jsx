import { motion, useReducedMotion } from 'motion/react';
import { asArray, asObject, hasText, labelOf, textOr } from '../dashboard/dashboardUtils';
import Icon from '../Icon';

function normalizePathway(recommendation) {
  const pathway = asObject(recommendation.pathway);
  const start = textOr(asObject(pathway.starting_position).label, textOr(pathway.start_career, 'Current stage'));
  const target = textOr(pathway.target_career, 'Target career');
  const nodes = asArray(pathway.path).filter(hasText);
  const route = [start, ...nodes.filter((n) => n !== start), target].filter((v, i, arr) => hasText(v) && arr.indexOf(v) === i);
  const stages = asArray(pathway.stages).map(asObject);
  return { route: route.length ? route : [start, target], stages, routeAvailable: pathway.route_available !== false, target, start };
}

function stageFor(items, route, index) {
  const node = route[index];
  const byTitle = items.find((s) => textOr(s.title) === node);
  return byTitle || items[index] || {};
}

export default function PathwayVisual({ recommendation }) {
  const reduce = useReducedMotion();
  const { route, stages, routeAvailable, target, start } = normalizePathway(recommendation);
  const items = route.map((node, index) => {
    const stage = stageFor(stages, route, index);
    const skills = asArray(stage.skills).map((s) => labelOf(s)).filter(Boolean).slice(0, 3);
    const learning = asArray(stage.learning).map((s) => labelOf(s)).filter(Boolean).slice(0, 2);
    return {
      node,
      kind: index === 0 ? 'current' : node === target ? 'target' : 'step',
      title: index === 0 ? 'Current stage' : node === target ? 'Target career' : `Career step ${index}`,
      skills,
      learning,
      why: textOr(stage.why, ''),
    };
  });

  if (!routeAvailable) {
    return (
      <div className="pathway-visual pathway-visual-unavailable">
        <div className="pathway-visual-head">
          <div>
            <p className="db-eyebrow">Career progression map</p>
            <h3>Preparation route</h3>
          </div>
        </div>
        <div className="pathway-unavailable-card">
          <span className="pathway-unavailable-icon"><Icon name="route" size={22} /></span>
          <div>
            <strong>No verified intermediate career route found</strong>
            <p>We can still show a preparation plan from <b>{start}</b> to <b>{target}</b> based on your profile and the target requirements. No unsupported career step is added.</p>
          </div>
        </div>
        <div className="pathway-timeline pathway-timeline-compact">
          {[{ node: start, kind: 'current', title: 'Current stage', skills: [], learning: [] }, { node: target, kind: 'target', title: 'Target career', skills: [], learning: [] }].map((item, index, arr) => (
            <div className="pathway-step" key={`${item.node}-${index}`}>
              <div className="pathway-step-marker-col">
                <span className={`pathway-step-dot ${item.kind}`}><Icon name={item.kind === 'target' ? 'target' : 'user'} size={15} /></span>
                {index < arr.length - 1 && <span className="pathway-step-line" aria-hidden="true" />}
              </div>
              <div className={`pathway-step-card ${item.kind}`}>
                <p className="db-eyebrow">{item.title}</p>
                <h4>{item.node}</h4>
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  return (
    <div className="pathway-visual">
      <div className="pathway-visual-head">
        <div>
          <p className="db-eyebrow">Career progression map</p>
          <h3>Your route from current stage to target career</h3>
        </div>
        <span className="pathway-visual-badge"><Icon name="route" size={14} /> {items.length} stage{items.length === 1 ? '' : 's'}</span>
      </div>

      <div className="pathway-timeline" aria-label="Career pathway timeline">
        {items.map((item, index) => (
          <motion.div
            className="pathway-step"
            key={`${item.node}-${index}`}
            initial={reduce ? false : { opacity: 0, y: 16 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true, amount: 0.25 }}
            transition={{ duration: 0.4, delay: index * 0.08 }}
          >
            <div className="pathway-step-marker-col">
              <span className={`pathway-step-dot ${item.kind}`}>
                <Icon name={item.kind === 'target' ? 'target' : item.kind === 'current' ? 'user' : 'sparkles'} size={16} />
              </span>
              {index < items.length - 1 && (
                <span className="pathway-step-line" aria-hidden="true">
                  {!reduce && <motion.span className="pathway-step-line-fill" initial={{ scaleY: 0 }} whileInView={{ scaleY: 1 }} viewport={{ once: true }} transition={{ duration: 0.7, delay: index * 0.12 }} />}
                </span>
              )}
            </div>
            <div className={`pathway-step-card ${item.kind}`}>
              <div className="pathway-step-card-top">
                <div>
                  <p className="db-eyebrow">{item.title}</p>
                  <h4>{item.node}</h4>
                </div>
                <span className={`pathway-step-tag ${item.kind}`}>{item.kind === 'target' ? 'Goal' : item.kind === 'current' ? 'Start' : 'Step'}</span>
              </div>
              {(item.skills.length > 0 || item.learning.length > 0) && (
                <div className="pathway-step-meta">
                  {item.skills.length > 0 && <p><Icon name="puzzle" size={14} /> <span><strong>Skills:</strong> {item.skills.join(', ')}</span></p>}
                  {item.learning.length > 0 && <p><Icon name="book-open" size={14} /> <span><strong>Learning:</strong> {item.learning.join(', ')}</span></p>}
                </div>
              )}
              {item.why && <p className="pathway-step-why">{item.why}</p>}
            </div>
          </motion.div>
        ))}
      </div>
      <div className="pathway-visual-legend">
        <span><i className="dot dot-start" /> Current stage</span>
        <span><i className="dot dot-mid" /> Skill / career step</span>
        <span><i className="dot dot-target" /> Target career</span>
      </div>
    </div>
  );
}
