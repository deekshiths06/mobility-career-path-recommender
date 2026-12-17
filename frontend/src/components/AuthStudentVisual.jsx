import collaborationImage from '../assets/auth-career-collaboration.jpg';

export default function AuthStudentVisual() {
  return (
    <div className="auth-student-visual auth-photo-visual" aria-hidden="true">
      <div className="auth-student-stage auth-photo-stage">
        <img
          className="auth-photo-image"
          src={collaborationImage}
          alt=""
          loading="eager"
          decoding="async"
          fetchPriority="high"
        />
        <div className="auth-photo-overlay" />
      </div>
    </div>
  );
}
