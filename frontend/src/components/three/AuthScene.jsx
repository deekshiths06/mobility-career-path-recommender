import { useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import { Float, RoundedBox, MeshDistortMaterial } from '@react-three/drei';
import * as THREE from 'three';

function FloatingPanel({ position, rotation, scale = 1, color = '#5f8ef2' }) {
  return (
    <Float speed={1.4} rotationIntensity={0.35} floatIntensity={0.8}>
      <group position={position} rotation={rotation} scale={scale}>
        <RoundedBox args={[1.2, 0.75, 0.08]} radius={0.08} smoothness={4}>
          <meshStandardMaterial color="#132b52" metalness={0.35} roughness={0.25} transparent opacity={0.94} />
        </RoundedBox>
        <RoundedBox args={[1.05, 0.55, 0.02]} radius={0.04} smoothness={2} position={[0, 0, 0.05]}>
          <meshStandardMaterial color={color} emissive={color} emissiveIntensity={0.5} metalness={0.2} roughness={0.2} transparent opacity={0.5} />
        </RoundedBox>
        {[-0.14, 0, 0.14].map((y, i) => (
          <mesh key={y} position={[-0.1 + i * 0.05, y, 0.07]}>
            <boxGeometry args={[0.7 - i * 0.12, 0.035, 0.01]} />
            <meshBasicMaterial color="#b9d8ff" transparent opacity={0.75} />
          </mesh>
        ))}
      </group>
    </Float>
  );
}

function OrbitRing({ radius = 1.8, color = '#6da7ff', speed = 0.2, tilt = [0.7, 0, 0], nodeCount = 5 }) {
  const ref = useRef();
  useFrame((_, d) => { if (ref.current) ref.current.rotation.z += d * speed; });
  return (
    <group rotation={tilt}>
      <mesh>
        <torusGeometry args={[radius, 0.014, 16, 120]} />
        <meshBasicMaterial color={color} transparent opacity={0.4} />
      </mesh>
      <group ref={ref}>
        {Array.from({ length: nodeCount }).map((_, i) => {
          const a = (i / nodeCount) * Math.PI * 2;
          return (
            <mesh key={i} position={[Math.cos(a) * radius, Math.sin(a) * radius, 0]}>
              <sphereGeometry args={[0.05, 14, 14]} />
              <meshStandardMaterial color="#9fd2ff" emissive="#6cb8ff" emissiveIntensity={1.8} toneMapped={false} />
            </mesh>
          );
        })}
      </group>
    </group>
  );
}

function Core({ accent }) {
  const ref = useRef();
  useFrame((s) => {
    if (!ref.current) return;
    ref.current.rotation.y = s.clock.elapsedTime * 0.28;
    ref.current.rotation.x = Math.sin(s.clock.elapsedTime * 0.25) * 0.12;
  });
  return (
    <group ref={ref}>
      <mesh>
        <icosahedronGeometry args={[0.95, 1]} />
        <meshStandardMaterial color={accent} metalness={0.6} roughness={0.18} wireframe transparent opacity={0.32} />
      </mesh>
      <mesh>
        <icosahedronGeometry args={[0.72, 5]} />
        <MeshDistortMaterial color={accent} emissive={accent} emissiveIntensity={0.7} metalness={0.3} roughness={0.15} distort={0.2} speed={1.8} transparent opacity={0.9} />
      </mesh>
      <mesh scale={1.7}>
        <sphereGeometry args={[0.72, 32, 32]} />
        <meshBasicMaterial color={accent} transparent opacity={0.06} />
      </mesh>
    </group>
  );
}

function GateArch() {
  const ref = useRef();
  useFrame((s) => { if (ref.current) ref.current.opacity = 0.35 + Math.sin(s.clock.elapsedTime * 1.2) * 0.12; });
  return (
    <group position={[0, -1.5, -1]}>
      <mesh position={[0, 0, 0]} rotation={[-Math.PI / 2, 0, 0]}>
        <ringGeometry args={[1.6, 1.66, 100, 1, 0, Math.PI]} />
        <meshBasicMaterial ref={ref} color="#6ea8ff" transparent opacity={0.5} side={THREE.DoubleSide} />
      </mesh>
      <mesh position={[0, -0.02, 0]} rotation={[-Math.PI / 2, 0, 0]}>
        <ringGeometry args={[1.1, 1.14, 100, 1, 0, Math.PI]} />
        <meshBasicMaterial color="#8fc5ff" transparent opacity={0.28} side={THREE.DoubleSide} />
      </mesh>
      {[-1.63, 1.63].map((x) => (
        <mesh key={x} position={[x, 0.7, 0]}>
          <cylinderGeometry args={[0.03, 0.03, 1.4, 16]} />
          <meshStandardMaterial color="#8dc0ff" emissive="#5aa0ff" emissiveIntensity={0.9} />
        </mesh>
      ))}
    </group>
  );
}

function CameraRig({ reducedMotion }) {
  useFrame((state) => {
    const t = state.clock.elapsedTime;
    const target = reducedMotion ? new THREE.Vector3(0, 0, 5.8) : new THREE.Vector3(Math.sin(t * 0.28) * 0.5 + state.pointer.x * 0.25, Math.cos(t * 0.2) * 0.24 + state.pointer.y * 0.15, 5.8);
    state.camera.position.lerp(target, 0.025);
    state.camera.lookAt(0, -0.1, 0);
  });
  return null;
}

export default function AuthScene({ reducedMotion = false, variant = 'login' }) {
  const accent = variant === 'register' ? '#7a8cff' : '#58b8ff';
  const group = useRef();
  useFrame((s) => {
    if (!group.current) return;
    const e = Math.min(s.clock.elapsedTime / 1.1, 1);
    const ease = 1 - Math.pow(1 - e, 3);
    group.current.scale.setScalar(reducedMotion ? 1 : 0.9 + ease * 0.1);
    group.current.position.y = reducedMotion ? 0 : (1 - ease) * -0.35;
  });
  return (
    <>
      <color attach="background" args={['#0a1f40']} />
      <fog attach="fog" args={['#0a1f40', 6, 16]} />
      <ambientLight intensity={0.8} />
      <directionalLight position={[4, 5, 4]} intensity={1.5} color="#f4f8ff" />
      <pointLight position={[-4, 2, 4]} intensity={20} color={accent} distance={18} />
      <pointLight position={[3, -2, 3]} intensity={12} color="#7f7cff" distance={16} />

      <group ref={group}>
        <Float speed={1.2} rotationIntensity={0.1} floatIntensity={0.35}><Core accent={accent} /></Float>
        <OrbitRing radius={1.6} color="#6da7ff" speed={0.22} tilt={[1.1, 0.4, 0]} nodeCount={6} />
        <OrbitRing radius={2.1} color="#8a7dff" speed={-0.16} tilt={[0.5, 0.8, 0]} nodeCount={8} />
        <OrbitRing radius={2.6} color="#5fd0d8" speed={0.1} tilt={[0.2, 1.0, 0.2]} nodeCount={10} />
        <GateArch />

        <FloatingPanel position={[-2.4, 1.2, -0.8]} rotation={[0.1, 0.45, -0.05]} scale={0.95} color={accent} />
        <FloatingPanel position={[2.45, 1.0, -1.1]} rotation={[0.05, -0.5, 0.06]} scale={0.9} color="#6fd0ff" />
        <FloatingPanel position={[2.2, -1.2, -0.6]} rotation={[-0.08, -0.35, -0.04]} scale={0.8} color="#8b93ff" />
        <FloatingPanel position={[-2.1, -1.15, -0.5]} rotation={[-0.06, 0.35, 0.04]} scale={0.72} color="#63c7b7" />

        {[[-1.8,-0.8,0.8],[1.8,1.5,0.6],[-0.8,1.8,-0.4],[0.9,-1.6,0.7],[-2.8,0.1,-0.3],[2.9,-0.2,-0.2],[0.2,2.0,0.4],[-0.3,-2.0,0.2]].map((p, i) => (
          <Float key={i} speed={1.8 + i * 0.08} rotationIntensity={0.4} floatIntensity={1.0}>
            <mesh position={p}>
              <octahedronGeometry args={[0.08 + (i % 3) * 0.025, 0]} />
              <meshStandardMaterial color={i % 2 ? '#79d9ff' : '#9a8fff'} emissive={i % 2 ? '#4fc7ff' : '#7a6dff'} emissiveIntensity={1.4} metalness={0.6} roughness={0.2} toneMapped={false} />
            </mesh>
          </Float>
        ))}
      </group>

      <mesh position={[0, -1.8, -1.8]} rotation={[-Math.PI / 2, 0, 0]}>
        <circleGeometry args={[3.8, 64]} />
        <meshBasicMaterial color="#2f5ea8" transparent opacity={0.14} />
      </mesh>
      <CameraRig reducedMotion={reducedMotion} />
    </>
  );
}

