import { useMemo, useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import { Float } from '@react-three/drei';
import * as THREE from 'three';

function Node({ position, color, active = false }) {
  const ref = useRef();
  useFrame((s) => { if (ref.current && active) ref.current.scale.setScalar(1 + Math.sin(s.clock.elapsedTime * 2.2) * 0.08); });
  return (
    <group position={position} ref={ref}>
      <mesh>
        <sphereGeometry args={[active ? 0.2 : 0.12, 24, 24]} />
        <meshStandardMaterial color={color} emissive={color} emissiveIntensity={active ? 2.2 : 1.1} metalness={0.2} roughness={0.25} toneMapped={false} />
      </mesh>
      <mesh rotation={[Math.PI / 2, 0, 0]}>
        <torusGeometry args={[active ? 0.36 : 0.24, 0.016, 12, 56]} />
        <meshBasicMaterial color={color} transparent opacity={active ? 0.85 : 0.28} />
      </mesh>
    </group>
  );
}

function SkillSymbol({ position, color, kind = 'gem' }) {
  const ref = useRef();
  useFrame((_, d) => { if (ref.current) { ref.current.rotation.y += d * 0.6; ref.current.rotation.x += d * 0.25; } });
  return (
    <Float speed={1.6} rotationIntensity={0.5} floatIntensity={0.9}>
      <mesh ref={ref} position={position}>
        {kind === 'box' ? <boxGeometry args={[0.34, 0.34, 0.34]} /> : kind === 'oct' ? <octahedronGeometry args={[0.26, 0]} /> : <icosahedronGeometry args={[0.24, 0]} />}
        <meshStandardMaterial color={color} emissive={color} emissiveIntensity={0.5} metalness={0.7} roughness={0.16} />
      </mesh>
    </Float>
  );
}

function Traveler({ points }) {
  const ref = useRef();
  useFrame((s) => {
    if (!ref.current || !points.length) return;
    const t = (s.clock.elapsedTime * 0.1) % 1;
    const idx = Math.floor(t * (points.length - 1));
    const p = points[idx];
    ref.current.position.set(p.x, p.y, p.z);
  });
  return (
    <mesh ref={ref}>
      <sphereGeometry args={[0.09, 16, 16]} />
      <meshStandardMaterial color="#ffffff" emissive="#7fd8ff" emissiveIntensity={3} toneMapped={false} />
    </mesh>
  );
}

export default function DashboardScene({ reducedMotion = false }) {
  const group = useRef();
  const points = useMemo(() => {
    const anchors = [new THREE.Vector3(-2.8, -0.8, -0.2), new THREE.Vector3(-1.0, 0.1, 0.3), new THREE.Vector3(0.6, -0.2, -0.1), new THREE.Vector3(2.4, 0.8, 0.2)];
    return new THREE.CatmullRomCurve3(anchors).getPoints(90);
  }, []);
  const geom = useMemo(() => new THREE.BufferGeometry().setFromPoints(points), [points]);

  useFrame((state) => {
    if (!group.current) return;
    const t = state.clock.elapsedTime;
    const e = Math.min(t / 1.0, 1);
    const ease = 1 - Math.pow(1 - e, 3);
    group.current.scale.setScalar(reducedMotion ? 1 : 0.88 + ease * 0.12);
    group.current.rotation.y = reducedMotion ? 0 : Math.sin(t * 0.25) * 0.16 + state.pointer.x * 0.12;
    group.current.rotation.x = reducedMotion ? 0 : Math.cos(t * 0.2) * 0.04 + state.pointer.y * 0.08;
    group.current.position.y = reducedMotion ? 0 : Math.sin(t * 0.45) * 0.06;
  });

  const nodeData = [
    { pos: [-2.8, -0.8, -0.2], color: '#6ea6ff', active: false },
    { pos: [-1.0, 0.1, 0.3], color: '#7ecbff', active: false },
    { pos: [0.6, -0.2, -0.1], color: '#8a84ff', active: false },
    { pos: [2.4, 0.8, 0.2], color: '#6fe3c2', active: true },
  ];

  return (
    <>
      <color attach="background" args={['#0a2042']} />
      <ambientLight intensity={0.85} />
      <directionalLight position={[4, 4, 5]} intensity={1.5} color="#f5f8ff" />
      <pointLight position={[-3, 2, 4]} intensity={18} color="#66b4ff" distance={16} />
      <pointLight position={[3, -1, 3]} intensity={12} color="#8b7cff" distance={16} />
      <group ref={group}>
        <primitive object={new THREE.Line(geom, new THREE.LineBasicMaterial({ color: '#8ec8ff', transparent: true, opacity: 0.95 }))} />
        {points.filter((_, i) => i % 5 === 0).map((p, i) => (
          <mesh key={i} position={[p.x, p.y, p.z]}>
            <sphereGeometry args={[0.032, 10, 10]} />
            <meshBasicMaterial color="#c9e6ff" transparent opacity={0.95} />
          </mesh>
        ))}
        {nodeData.map((n, i) => <Node key={i} position={n.pos} color={n.color} active={n.active} />)}
        {!reducedMotion && <Traveler points={points} />}

        <SkillSymbol position={[-2.0, 1.0, -0.6]} color="#7aa8ff" kind="gem" />
        <SkillSymbol position={[0.2, 1.2, 0.2]} color="#67d7d1" kind="oct" />
        <SkillSymbol position={[1.8, -1.0, -0.2]} color="#9a8cff" kind="box" />
        <SkillSymbol position={[-0.8, -1.2, 0.6]} color="#78c6ff" kind="gem" />
        <SkillSymbol position={[2.6, 0.1, -0.8]} color="#ffd27a" kind="oct" />

        <mesh position={[0, -1.5, -1.2]} rotation={[-Math.PI / 2, 0, 0]}>
          <ringGeometry args={[2.1, 2.15, 100]} />
          <meshBasicMaterial color="#6ea8ff" transparent opacity={0.34} />
        </mesh>
        <mesh position={[0, -1.5, -1.2]} rotation={[-Math.PI / 2, 0, 0]}>
          <ringGeometry args={[3.0, 3.03, 120]} />
          <meshBasicMaterial color="#567fc2" transparent opacity={0.18} />
        </mesh>
        <mesh position={[0, -1.5, -1.2]} rotation={[-Math.PI / 2, 0, 0]}>
          <circleGeometry args={[3.2, 64]} />
          <meshBasicMaterial color="#2f5ea8" transparent opacity={0.12} />
        </mesh>
      </group>
    </>
  );
}
