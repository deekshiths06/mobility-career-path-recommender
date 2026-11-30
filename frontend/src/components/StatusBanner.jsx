import Icon from './Icon';

const iconNames = {
  info: 'info',
  success: 'check-circle',
  warning: 'alert',
  error: 'x-circle',
};

export default function StatusBanner({ type = 'info', title, message }) {
  if (!message && !title) return null;
  return (
    <div className={`status-banner status-${type}`} role={type === 'error' ? 'alert' : 'status'}>
      <Icon name={iconNames[type] || 'info'} size={20} />
      <div>
        {title && <strong>{title}</strong>}
        {message && <p>{message}</p>}
      </div>
    </div>
  );
}
