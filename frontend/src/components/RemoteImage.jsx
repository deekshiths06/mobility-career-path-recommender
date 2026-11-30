import { useState } from 'react';

export default function RemoteImage({
  src,
  fallback,
  alt,
  className = '',
  loading = 'lazy',
  ...props
}) {
  const [currentSrc, setCurrentSrc] = useState(src);

  return (
    <img
      {...props}
      className={className}
      src={currentSrc}
      alt={alt}
      loading={loading}
      decoding="async"
      onError={() => {
        if (fallback && currentSrc !== fallback) setCurrentSrc(fallback);
      }}
    />
  );
}
