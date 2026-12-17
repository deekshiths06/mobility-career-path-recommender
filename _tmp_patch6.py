from pathlib import Path
p=Path('frontend/src/components/AuthStudentVisual.jsx')
p.write_text(r"""import { motion, useReducedMotion } from 'motion/react';
import Icon from './Icon';

const BUBBLES = [
  { label: 'Higher Studies', icon: 'graduation-cap', x: 62, y: 12, delay: 0.1 },
  { label: 'Job Opportunities', icon: 'briefcase', x: 78, y: 36, delay: 0.25 },
  { label: 'Skills', icon: 'sparkles', x: 6, y: 18, delay: 0.18 },
  { label: 'Career Growth', icon: 'route', x: 74, y: 62, delay: 0.35 },
  { label: 'Professional Development', icon: 'target', x: 2, y: 52, delay: 0.42 },
];

export default function AuthStudentVisual() {
  const reduce = useReducedMotion();
  const anim = (delay = 0) => reduce ? {} : { initial: { opacity: 0, y: 10 }, animate: { opacity: 1, y: 0 }, transition: { duration: 0.7, delay, ease: [0.22, 1, 0.36, 1] } };

  return (
    <div className="auth-student-visual" aria-hidden="true">
      <div className="auth-student-glow auth-student-glow-a" />
      <div className="auth-student-glow auth-student-glow-b" />
      <div className="auth-student-stage">
        <svg className="auth-student-svg" viewBox="0 0 520 560" role="img" aria-label="A college student thoughtfully planning their future career" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="asv-sky" x1="0" y1="0" x2="0.3" y2="1">
              <stop offset="0%" stopColor="#1a3f73" />
              <stop offset="100%" stopColor="#0a1d3a" />
            </linearGradient>
            <linearGradient id="asv-floor" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#16345f" />
              <stop offset="100%" stopColor="#091a33" />
            </linearGradient>
            <linearGradient id="asv-shirt" x1="0" y1="0" x2="0.2" y2="1">
              <stop offset="0%" stopColor="#3a7bd5" />
              <stop offset="100%" stopColor="#245fa8" />
            </linearGradient>
            <linearGradient id="asv-jeans" x1="0" y1="0" x2="0.2" y2="1">
              <stop offset="0%" stopColor="#2b3f5e" />
              <stop offset="100%" stopColor="#182840" />
            </linearGradient>
            <linearGradient id="asv-skin" x1="0.2" y1="0" x2="0.6" y2="1">
              <stop offset="0%" stopColor="#e8c4a0" />
              <stop offset="100%" stopColor="#d4a87a" />
            </linearGradient>
            <linearGradient id="asv-skin-shadow" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#d4a87a" />
              <stop offset="100%" stopColor="#c08d60" />
            </linearGradient>
            <linearGradient id="asv-hair" x1="0.2" y1="0" x2="0.7" y2="1">
              <stop offset="0%" stopColor="#2a1f1a" />
              <stop offset="100%" stopColor="#14100e" />
            </linearGradient>
            <linearGradient id="asv-laptop" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#d7e2f0" />
              <stop offset="100%" stopColor="#9fb3cc" />
            </linearGradient>
            <linearGradient id="asv-screen" x1="0" y1="0" x2="0.3" y2="1">
              <stop offset="0%" stopColor="#2a6fbd" />
              <stop offset="100%" stopColor="#133a6a" />
            </linearGradient>
            <radialGradient id="asv-lamp" cx="50%" cy="30%" r="60%">
              <stop offset="0%" stopColor="#ffe6a8" stopOpacity="0.55" />
              <stop offset="100%" stopColor="#ffe6a8" stopOpacity="0" />
            </radialGradient>
            <filter id="asv-soft" x="-10%" y="-10%" width="130%" height="140%">
              <feDropShadow dx="0" dy="8" stdDeviation="6" floodColor="#000" floodOpacity="0.25" />
            </filter>
            <filter id="asv-glow" x="-20%" y="-20%" width="140%" height="140%">
              <feGaussianBlur stdDeviation="3" result="blur" />
              <feMerge>
                <feMergeNode in="blur" />
                <feMergeNode in="SourceGraphic" />
              </feMerge>
            </filter>
          </defs>

          {/* background atmosphere */}
          <ellipse cx="260" cy="470" rx="220" ry="38" fill="#061429" opacity="0.9" />
          <ellipse cx="260" cy="210" rx="210" ry="170" fill="url(#asv-lamp)" />

          {/* desk */}
          <g filter="url(#asv-soft)">
            <rect x="90" y="390" width="340" height="18" rx="5" fill="#5a4638" />
            <rect x="90" y="390" width="340" height="6" rx="3" fill="#7a6252" opacity="0.7" />
            <rect x="115" y="408" width="16" height="95" rx="3" fill="#4a3a2f" />
            <rect x="389" y="408" width="16" height="95" rx="3" fill="#4a3a2f" />
            <rect x="105" y="495" width="36" height="8" rx="2" fill="#3a2d25" />
            <rect x="379" y="495" width="36" height="8" rx="2" fill="#3a2d25" />
          </g>

          {/* books stack */}
          <g>
            <rect x="120" y="352" width="72" height="14" rx="3" fill="#3f6fb0" />
            <rect x="124" y="340" width="66" height="14" rx="3" fill="#5aa0a8" />
            <rect x="122" y="328" width="68" height="14" rx="3" fill="#d9a45a" />
            <rect x="130" y="332" width="30" height="3" rx="1" fill="#fff" opacity="0.35" />
          </g>

          {/* laptop */}
          <g>
            <path d="M320 330 L430 330 L440 392 L310 392 Z" fill="url(#asv-laptop)" />
            <path d="M328 336 L422 336 L430 386 L318 386 Z" fill="url(#asv-screen)" />
            {/* screen content - simple career chart */}
            <polyline points="338,372 355,360 372,365 392,348 412,352" fill="none" stroke="#7fd3ff" strokeWidth="2.2" strokeLinecap="round" />
            <circle cx="355" cy="360" r="2.5" fill="#9fe3ff" />
            <circle cx="392" cy="348" r="2.5" fill="#9fe3ff" />
            <rect x="340" y="350" width="18" height="3" rx="1" fill="#9cc9f0" opacity="0.5" />
            <rect x="340" y="356" width="12" height="3" rx="1" fill="#9cc9f0" opacity="0.35" />
            <path d="M300 392 L450 392 L455 402 L295 402 Z" fill="#b8c9dc" />
            <rect x="360" y="394" width="30" height="4" rx="1.5" fill="#8ea3ba" />
          </g>

          {/* coffee mug */}
          <g>
            <rect x="458" y="358" width="26" height="32" rx="4" fill="#e6eef7" />
            <path d="M484 365 Q495 365 495 374 Q495 383 484 383" fill="none" stroke="#e6eef7" strokeWidth="2.5" />
            <path d="M464 354 C466 348 470 348 468 342" fill="none" stroke="#cfe2f7" strokeWidth="1.5" strokeLinecap="round" opacity="0.7" />
            <path d="M472 352 C474 346 478 346 476 340" fill="none" stroke="#cfe2f7" strokeWidth="1.5" strokeLinecap="round" opacity="0.7" />
          </g>

          {/* plant */}
          <g transform="translate(52,300)">
            <rect x="18" y="58" width="34" height="34" rx="4" fill="#b07a4a" />
            <rect x="16" y="54" width="38" height="8" rx="2" fill="#c89262" />
            <ellipse cx="35" cy="30" rx="10" ry="26" fill="#3f8a5a" />
            <ellipse cx="20" cy="40" rx="9" ry="20" fill="#2f7a4d" transform="rotate(-25 20 40)" />
            <ellipse cx="50" cy="40" rx="9" ry="20" fill="#4a9a68" transform="rotate(25 50 40)" />
            <ellipse cx="35" cy="18" rx="7" ry="16" fill="#5aaa76" />
          </g>

          {/* chair back */}
          <path d="M170 235 C170 200 200 185 260 185 C320 185 350 200 350 245 L345 360 L175 360 Z" fill="#1f3f66" />
          <path d="M185 245 C185 215 210 200 260 200 C310 200 335 215 335 250 L330 345 L190 345 Z" fill="#274d79" />

          {/* person - seated student */}
          <g>
            {/* legs / jeans */}
            <path d="M215 395 L200 500 L235 500 L255 420 L275 500 L310 500 L295 395 Z" fill="url(#asv-jeans)" />
            <path d="M255 400 L255 445" stroke="#15243a" strokeWidth="2" opacity="0.5" />
            {/* shoes */}
            <ellipse cx="215" cy="505" rx="32" ry="10" fill="#1a2333" />
            <ellipse cx="295" cy="505" rx="32" ry="10" fill="#1a2333" />
            <ellipse cx="215" cy="502" rx="24" ry="5" fill="#2a3a52" />
            <ellipse cx="295" cy="502" rx="24" ry="5" fill="#2a3a52" />

            {/* torso / shirt */}
            <path d="M205 270 C200 300 195 350 210 400 L300 400 C315 350 310 300 305 270 C290 255 230 255 205 270 Z" fill="url(#asv-shirt)" />
            {/* collar */}
            <path d="M240 262 L255 290 L270 262" fill="none" stroke="#8fb7e8" strokeWidth="2" />
            <path d="M248 268 L255 305 L262 268" fill="#2f66aa" opacity="0.5" />
            {/* shirt folds */}
            <path d="M235 320 C245 335 265 335 275 320" fill="none" stroke="#1f528f" strokeWidth="1.5" opacity="0.5" />
            <path d="M225 365 C240 378 270 378 285 365" fill="none" stroke="#1f528f" strokeWidth="1.5" opacity="0.4" />

            {/* neck */}
            <path d="M242 245 L242 272 C242 280 268 280 268 272 L268 245 Z" fill="url(#asv-skin-shadow)" />

            {/* head */}
            <g>
              <ellipse cx="255" cy="200" rx="48" ry="54" fill="url(#asv-skin)" />
              {/* ear */}
              <ellipse cx="208" cy="205" rx="6" ry="9" fill="#dba97a" />
              <ellipse cx="302" cy="205" rx="6" ry="9" fill="#dba97a" />
              {/* hair */}
              <path d="M207 200 C205 165 225 145 255 142 C290 140 310 165 308 200 C305 185 295 168 275 162 C260 158 245 160 232 170 C218 180 210 190 207 200 Z" fill="url(#asv-hair)" />
              <path d="M210 195 C215 175 235 160 260 158 C285 158 300 175 302 198 C298 182 282 170 258 168 C235 168 218 182 210 195 Z" fill="#3a2e28" />
              {/* eyebrows - thoughtful slight furrow */}
              <path d="M225 192 Q235 187 248 190" fill="none" stroke="#3a2a22" strokeWidth="2.2" strokeLinecap="round" />
              <path d="M262 190 Q275 187 285 192" fill="none" stroke="#3a2a22" strokeWidth="2.2" strokeLinecap="round" />
              {/* eyes looking up-left (thinking) */}
              <g>
                <ellipse cx="236" cy="208" rx="5" ry="3.2" fill="#2f2522" />
                <circle cx="234.5" cy="207" r="1.2" fill="#fff" />
                <ellipse cx="274" cy="208" rx="5" ry="3.2" fill="#2f2522" />
                <circle cx="272.5" cy="207" r="1.2" fill="#fff" />
              </g>
              {/* eyelids - slightly narrowed thoughtful */}
              <path d="M226 204 Q236 200 246 204" fill="none" stroke="#b8876a" strokeWidth="1.2" />
              <path d="M264 204 Q274 200 284 204" fill="none" stroke="#b8876a" strokeWidth="1.2" />
              {/* nose */}
              <path d="M252 198 L248 224 Q255 228 262 224" fill="none" stroke="#c99674" strokeWidth="2" strokeLinecap="round" />
              {/* mouth - slight thoughtful closed smile */}
              <path d="M244 238 Q255 243 266 238" fill="none" stroke="#a86f5a" strokeWidth="2" strokeLinecap="round" />
              {/* cheek warmth */}
              <ellipse cx="228" cy="222" rx="7" ry="4" fill="#e8a89a" opacity="0.35" />
              <ellipse cx="282" cy="222" rx="7" ry="4" fill="#e8a89a" opacity="0.35" />
            </g>

            {/* left arm resting on table */}
            <path d="M210 285 C175 310 155 350 165 385 L200 390 C195 355 210 325 235 305 Z" fill="url(#asv-shirt)" />
            {/* left hand on table */}
            <path d="M160 382 C150 382 148 395 155 400 L190 400 L195 385 Z" fill="url(#asv-skin)" />

            {/* right arm - hand on chin (thinking pose) */}
            <path d="M300 285 C340 305 355 330 340 365 L315 355 C325 330 315 315 290 300 Z" fill="url(#asv-shirt)" />
            {/* right forearm up to chin */}
            <path d="M340 365 C335 345 320 320 300 310 L290 330 C305 340 315 355 318 372 Z" fill="url(#asv-skin)" />
            {/* hand on chin */}
            <g>
              <ellipse cx="292" cy="252" rx="14" ry="16" fill="url(#asv-skin)" />
              {/* fingers curled under chin */}
              <path d="M282 242 C278 248 278 258 282 264" fill="none" stroke="#d4a07a" strokeWidth="2.5" strokeLinecap="round" />
              <path d="M288 238 C283 246 283 258 287 266" fill="none" stroke="#d4a07a" strokeWidth="2.5" strokeLinecap="round" />
              <path d="M295 238 C291 246 291 256 294 264" fill="none" stroke="#d4a07a" strokeWidth="2.5" strokeLinecap="round" />
              <path d="M302 242 C300 248 299 255 300 260" fill="none" stroke="#d4a07a" strokeWidth="2.2" strokeLinecap="round" />
              {/* thumb */}
              <path d="M280 255 C272 258 270 266 275 272" fill="none" stroke="#d4a07a" strokeWidth="2.8" strokeLinecap="round" />
            </g>
          </g>

          {/* small floating sparkles */}
          <g fill="#8fd3ff" filter="url(#asv-glow)">
            <circle cx="445" cy="120" r="3" opacity="0.9" />
            <circle cx="90" cy="150" r="2.5" opacity="0.7" />
            <circle cx="470" cy="280" r="2" opacity="0.6" />
            <path d="M430 90 L433 97 L440 100 L433 103 L430 110 L427 103 L420 100 L427 97 Z" fill="#ffd88a" opacity="0.9" />
            <path d="M70 280 L72 285 L77 287 L72 289 L70 294 L68 289 L63 287 L68 285 Z" fill="#ffd88a" opacity="0.7" />
          </g>
        </svg>

        {/* thought bubbles (HTML overlay for crisp text) */}
        {BUBBLES.map((b, i) => (
          <motion.div
            key={b.label}
            className={`auth-thought auth-thought-${i + 1}`}
            style={{ left: `${b.x}%`, top: `${b.y}%` }}
            {...anim(b.delay)}
          >
            <span className="auth-thought-icon"><Icon name={b.icon} size={14} /></span>
            <span className="auth-thought-label">{b.label}</span>
          </motion.div>
        ))}

        {/* thought connectors */}
        <svg className="auth-thought-connectors" viewBox="0 0 520 560" aria-hidden="true">
          <circle cx="305" cy="145" r="5" fill="#c9ddf5" opacity="0.35" />
          <circle cx="322" cy="128" r="8" fill="#c9ddf5" opacity="0.25" />
          <circle cx="210" cy="140" r="4" fill="#c9ddf5" opacity="0.3" />
          <circle cx="195" cy="125" r="7" fill="#c9ddf5" opacity="0.22" />
        </svg>
      </div>
      <p className="auth-visual-caption">
        <Icon name="compass" size={14} />
        Plan your next step with clarity
      </p>
    </div>
  );
}
""", encoding='utf-8')
print('ok')
