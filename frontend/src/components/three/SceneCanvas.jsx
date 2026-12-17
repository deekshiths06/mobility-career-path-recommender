import { Suspense, useState } from 'react';
import { Canvas } from '@react-three/fiber';

function canUseWebGL() {
  if (typeof window === 'undefined') return false;
  try {
    const c = document.createElement('canvas');
    return Boolean(window.WebGLRenderingContext && (c.getContext('webgl') || c.getContext('experimental-webgl')));
  } catch {
    return false;
  }
}

export default function SceneCanvas({
  children,
  className = '',
  fallback = null,
  camera = { position: [0, 0, 8], fov: 45 },
  dpr = [1, 1.8],
  interactive = false,
}) {
  const [webgl] = useState(canUseWebGL);

  if (!webgl) {
    return <div className={`scene-fallback ${className}`.trim()}>{fallback}</div>;
  }

  return (
    <div className={`scene-canvas-wrap ${className}`.trim()} aria-hidden="true" style={interactive ? { pointerEvents: 'auto' } : undefined}>
      <Suspense fallback={<div className="scene-loading">{fallback}</div>}>
        <Canvas
          camera={camera}
          dpr={dpr}
          frameloop="always"
          gl={{ antialias: true, alpha: true, powerPreference: 'high-performance' }}
          onCreated={({ gl }) => { gl.setClearColor(0x000000, 0); }}
        >
          {children}
        </Canvas>
      </Suspense>
    </div>
  );
}
