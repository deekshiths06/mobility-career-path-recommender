import { useEffect, useMemo, useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import { Float, RoundedBox, Torus, Octahedron } from '@react-three/drei';
import * as THREE from 'three';

function GraduationCap({ position = [0, 0, 0], scale = 1, color = '#5b8def' }) {
  const ref = useRef();
  useFrame((s) => { if (ref.current) { ref.current.rotation.y = s.clock.elapsedTime * 0.35; ref.current.rotation.z = Math.sin(s.clock.elapsedTime * 0.8) * 0.08; } });
  return (
    <group ref={ref} position={position} scale={scale}>
      <mesh rotation={[0, Math.PI / 4, 0]} position={[0, 0.18, 0]}>
        <boxGeometry args={[1.2, 0.06, 1.2]} />
        <meshStandardMaterial color={color} metalness={0.55} roughness={0.22} />
      </mesh>
      <mesh position={[0, -0.05, 0]}>
        <cylinderGeometry args={[0.32, 0.36, 0.35, 24]} />
        <meshStandardMaterial color="#1a2f52" metalness={0.3} roughness={0.4} />
      </mesh>
      <mesh position={[0.45, -0.15, 0.45]} rotation={[0.3, 0.4, 0]}>
        <cylinderGeometry args={[0.015, 0.015, 0.7, 8]} />
        <meshStandardMaterial color="#f0c36a" metalness={0.8} roughness={0.15} />
      </mesh>
      <mesh position={[0.52, -0.5, 0.58]}>
        <sphereGeometry args={[0.06, 12, 12]} />
        <meshStandardMaterial color="#f0c36a" emissive="#f0c36a" emissiveIntensity={0.4} metalness={0.7} roughness={0.2} />
      </mesh>
    </group>
  );
}

function Book({ position = [0, 0, 0], scale = 1, color = '#7c6cf0' }) {
  const ref = useRef();
  useFrame((s) => { if (ref.current) ref.current.rotation.y = -0.4 + Math.sin(s.clock.elapsedTime * 0.7) * 0.18; });
  return (
    <group ref={ref} position={position} scale={scale} rotation={[0.2, -0.4, 0.1]}>
      <RoundedBox args={[0.95, 0.18, 0.72]} radius={0.03} smoothness={4} position={[0, 0, 0]}>
        <meshStandardMaterial color={color} metalness={0.25} roughness={0.35} />
      </RoundedBox>
      <RoundedBox args={[0.9, 0.12, 0.66]} radius={0.02} smoothness={4} position={[0.02, 0.02, 0]}>
        <meshStandardMaterial color="#f4f7fb" metalness={0.05} roughness={0.6} />
      </RoundedBox>
      <mesh position={[-0.45, 0.02, 0]}>
        <boxGeometry args={[0.06, 0.2, 0.74]} />
        <meshStandardMaterial color="#4a3fb5" metalness={0.3} roughness={0.4} />
      </mesh>
    </group>
  );
}

function Briefcase({ position = [0, 0, 0], scale = 1, color = '#2f6fd6' }) {
  const ref = useRef();
  useFrame((s) => { if (ref.current) ref.current.rotation.y = 0.35 + Math.sin(s.clock.elapsedTime * 0.5) * 0.2; });
  return (
    <group ref={ref} position={position} scale={scale} rotation={[0.1, 0.35, 0]}>
      <RoundedBox args={[1.1, 0.72, 0.32]} radius={0.08} smoothness={4}>
        <meshStandardMaterial color={color} metalness={0.5} roughness={0.22} />
      </RoundedBox>
      <RoundedBox args={[1.12, 0.08, 0.34]} radius={0.02} smoothness={2} position={[0, 0.05, 0]}>
        <meshStandardMaterial color="#8fb7ff" metalness={0.7} roughness={0.18} />
      </RoundedBox>
      <mesh position={[0, 0.44, 0]}>
        <torusGeometry args={[0.18, 0.035, 12, 32, Math.PI]} />
        <meshStandardMaterial color="#d7e5fb" metalness={0.9} roughness={0.12} />
      </mesh>
      <mesh position={[0, -0.02, 0.165]}>
        <boxGeometry args={[0.18, 0.1, 0.02]} />
        <meshStandardMaterial color="#f0c36a" metalness={0.8} roughness={0.2} />
      </mesh>
    </group>
  );
}

function Laptop({ position = [0, 0, 0], scale = 1 }) {
  const ref = useRef();
  useFrame((s) => { if (ref.current) ref.current.rotation.y = 0.5 + Math.sin(s.clock.elapsedTime * 0.6) * 0.15; });
  return (
    <group ref={ref} position={position} scale={scale} rotation={[0.15, 0.5, 0]}>
      <RoundedBox args={[1.1, 0.06, 0.75]} radius={0.03} smoothness={4}>
        <meshStandardMaterial color="#8ea6c8" metalness={0.7} roughness={0.2} />
      </RoundedBox>
      <group position={[0, 0.38, -0.34]} rotation={[-0.35, 0, 0]}>
        <RoundedBox args={[1.05, 0.68, 0.04]} radius={0.03} smoothness={4}>
          <meshStandardMaterial color="#7f98bb" metalness={0.7} roughness={0.2} />
        </RoundedBox>
        <mesh position={[0, 0, 0.025]}>
          <planeGeometry args={[0.92, 0.56]} />
          <meshStandardMaterial color="#3aa0ff" emissive="#2f86e8" emissiveIntensity={1.4} toneMapped={false} />
        </mesh>
      </group>
    </group>
  );
}

function PathOrb({ position, color = '#63b3ff', scale = 1 }) {
  return (
    <Float speed={1.8} rotationIntensity={0.4} floatIntensity={0.8}>
      <mesh position={position} scale={scale}>
        <sphereGeometry args={[0.18, 24, 24]} />
        <meshStandardMaterial color={color} emissive={color} emissiveIntensity={1.4} metalness={0.2} roughness={0.2} toneMapped={false} />
      </mesh>
    </Float>
  );
}

function SkillGem({ position, color = '#8b7cf6', scale = 1, type = 'ico' }) {
  const ref = useRef();
  useFrame((_, d) => { if (ref.current) { ref.current.rotation.y += d * 0.6; ref.current.rotation.x += d * 0.25; } });
  return (
    <Float speed={1.4} rotationIntensity={0.3} floatIntensity={0.9}>
      <mesh ref={ref} position={position} scale={scale}>
        {type === 'oct' ? <octahedronGeometry args={[0.3, 0]} /> : <icosahedronGeometry args={[0.28, 0]} />}
        <meshStandardMaterial color={color} metalness={0.65} roughness={0.12} emissive={color} emissiveIntensity={0.45} />
      </mesh>
    </Float>
  );
}

function CareerPathway({ reducedMotion }) {
  const points = useMemo(() => {
    const anchors = [
      new THREE.Vector3(-4.2, -1.4, -0.8),
      new THREE.Vector3(-2.2, -0.4, 0.4),
      new THREE.Vector3(-0.4, 0.7, -0.2),
      new THREE.Vector3(1.6, -0.1, 0.5),
      new THREE.Vector3(3.8, 1.0, -0.2),
    ];
    const curve = new THREE.CatmullRomCurve3(anchors);
    return curve.getPoints(120);
  }, []);
  const lineGeom = useMemo(() => new THREE.BufferGeometry().setFromPoints(points), [points]);
  const tubeGeom = useMemo(() => {
    const anchors = [new THREE.Vector3(-4.2, -1.4, -0.8), new THREE.Vector3(-2.2, -0.4, 0.4), new THREE.Vector3(-0.4, 0.7, -0.2), new THREE.Vector3(1.6, -0.1, 0.5), new THREE.Vector3(3.8, 1.0, -0.2)];
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(anchors), 120, 0.035, 8, false);
  }, []);
  const pulse = useRef();
  useFrame((s) => { if (pulse.current) pulse.current.opacity = 0.35 + Math.sin(s.clock.elapsedTime * 1.8) * 0.18; });
  const nodePositions = [[-4.2,-1.4,-0.8],[-2.2,-0.4,0.4],[-0.4,0.7,-0.2],[1.6,-0.1,0.5],[3.8,1.0,-0.2]];
  

  return (
    <group>
      <mesh geometry={tubeGeom}>
        <meshStandardMaterial ref={pulse} color="#6aa7ff" emissive="#4f8fff" emissiveIntensity={1.2} transparent opacity={0.45} toneMapped={false} />
      </mesh>
      <primitive object={new THREE.Line(lineGeom, new THREE.LineBasicMaterial({ color: '#b7dcff', transparent: true, opacity: 0.55 }))} />
      {nodePositions.map((p, i) => {
        const active = i === 4;
        return (
          <group key={i} position={p}>
            <mesh>
              <sphereGeometry args={[active ? 0.2 : 0.13, 24, 24]} />
              <meshStandardMaterial color={active ? '#6fe3ff' : '#7fb0ff'} emissive={active ? '#6fe3ff' : '#4f8dff'} emissiveIntensity={active ? 2.2 : 1.1} toneMapped={false} />
            </mesh>
            <mesh rotation={[Math.PI / 2, 0, 0]}>
              <torusGeometry args={[active ? 0.36 : 0.24, 0.012, 12, 60]} />
              <meshBasicMaterial color={active ? '#8ff0ff' : '#7db7ff'} transparent opacity={active ? 0.9 : 0.35} />
            </mesh>
          </group>
        );
      })}
      {points.filter((_, i) => i % 8 === 0).map((p, i) => (
        <mesh key={i} position={[p.x, p.y, p.z]}>
          <sphereGeometry args={[0.028, 8, 8]} />
          <meshBasicMaterial color="#c9e8ff" transparent opacity={0.85} />
        </mesh>
      ))}
      {!reducedMotion && <Traveler points={points} />}
    </group>
  );
}

function Traveler({ points }) {
  const ref = useRef();
  const trail = useRef();
  useFrame((s) => {
    if (!ref.current || !points.length) return;
    const t = (s.clock.elapsedTime * 0.07) % 1;
    const idx = Math.floor(t * (points.length - 1));
    const p = points[idx];
    ref.current.position.set(p.x, p.y, p.z);
    if (trail.current) {
      trail.current.position.set(p.x, p.y, p.z);
      trail.current.scale.setScalar(1 + Math.sin(s.clock.elapsedTime * 4) * 0.15);
    }
  });
  return (
    <group>
      <mesh ref={ref}>
        <sphereGeometry args={[0.1, 16, 16]} />
        <meshStandardMaterial color="#ffffff" emissive="#7fd8ff" emissiveIntensity={3} toneMapped={false} />
      </mesh>
      <mesh ref={trail}>
        <sphereGeometry args={[0.22, 16, 16]} />
        <meshBasicMaterial color="#7fd8ff" transparent opacity={0.18} />
      </mesh>
    </group>
  );
}

function FloatingShapes() {
  const group = useRef();
  useFrame((s) => {
    if (!group.current) return;
    const t = s.clock.elapsedTime;
    group.current.rotation.y = Math.sin(t * 0.1) * 0.12;
    group.current.position.y = Math.sin(t * 0.28) * 0.06;
    group.current.position.x = Math.sin(t * 0.12) * 0.08;
  });
  return (
    <group ref={group}>
      <Float speed={1.6} rotationIntensity={0.7} floatIntensity={1.0}><GraduationCap position={[-3.8, 1.5, -0.3]} scale={0.95} color="#5a86f0" /></Float>
      <Float speed={1.3} rotationIntensity={0.7} floatIntensity={1.0}><Book position={[3.9, 1.4, -0.1]} scale={1.05} color="#7668e8" /></Float>
      <Float speed={1.1} rotationIntensity={0.5} floatIntensity={0.9}><Briefcase position={[4.1, -1.4, 0.2]} scale={0.9} color="#2f73d8" /></Float>
      <Float speed={1.2} rotationIntensity={0.5} floatIntensity={0.9}><Laptop position={[-3.8, -1.5, 0.3]} scale={0.9} /></Float>
      <Float speed={1.5} rotationIntensity={0.8} floatIntensity={1}>
        <group position={[0.2, 2.0, -1.0]} scale={0.9}>
          <Torus args={[0.45, 0.07, 16, 48]} rotation={[1.1, 0.3, 0]}>
            <meshStandardMaterial color="#5fd0d6" metalness={0.75} roughness={0.12} emissive="#3ab8c2" emissiveIntensity={0.3} />
          </Torus>
          <Octahedron args={[0.22, 0]}>
            <meshStandardMaterial color="#8fe7ff" emissive="#4ecbff" emissiveIntensity={0.8} metalness={0.4} roughness={0.2} toneMapped={false} />
          </Octahedron>
        </group>
      </Float>

      <SkillGem position={[-1.8, 2.0, -1.2]} color="#7c8cff" scale={1} />
      <SkillGem position={[2.1, 2.0, -1.0]} color="#59c5f8" scale={0.8} type="oct" />
      <SkillGem position={[-0.5, -2.0, -0.8]} color="#8a74f0" scale={0.85} />
      <SkillGem position={[1.0, -1.9, -1.4]} color="#63d8c8" scale={0.7} type="oct" />

      <PathOrb position={[-4.8, 0.2, -1.5]} color="#6ecbff" scale={1} />
      <PathOrb position={[4.8, 0.4, -1.2]} color="#9a8dff" scale={0.9} />
      <PathOrb position={[-2.2, -0.2, 1.2]} color="#7ad7ff" scale={0.7} />
      <PathOrb position={[2.8, -0.8, 1.1]} color="#7fd8c8" scale={0.65} />

      <mesh position={[0, 0, -3.2]} rotation={[0, 0, 0]}>
        <torusGeometry args={[2.9, 0.012, 16, 140]} />
        <meshBasicMaterial color="#5f8fe8" transparent opacity={0.2} />
      </mesh>
      <mesh position={[0, 0, -3.2]} rotation={[0.5, 0.4, 0]}>
        <torusGeometry args={[3.6, 0.01, 16, 140]} />
        <meshBasicMaterial color="#7fb3ff" transparent opacity={0.13} />
      </mesh>
      <mesh position={[0, -0.3, -4.5]}>
        <sphereGeometry args={[2.2, 32, 32]} />
        <meshBasicMaterial color="#2f5ea8" transparent opacity={0.06} />
      </mesh>
    </group>
  );
}

function CameraRig({ reducedMotion }) {
  const pointer = useRef({ x: 0, y: 0 });
  useEffect(() => {
    if (typeof window === 'undefined') return undefined;
    const onMove = (e) => {
      pointer.current.x = (e.clientX / window.innerWidth) * 2 - 1;
      pointer.current.y = -((e.clientY / window.innerHeight) * 2 - 1);
    };
    window.addEventListener('pointermove', onMove);
    return () => window.removeEventListener('pointermove', onMove);
  }, []);
  useFrame((state) => {
    const t = state.clock.elapsedTime;
    const p = pointer.current;
    const target = reducedMotion
      ? new THREE.Vector3(0, 0, 7.8)
      : new THREE.Vector3(Math.sin(t * 0.16) * 0.7 + p.x * 0.35, Math.cos(t * 0.13) * 0.28 + p.y * 0.2, 7.8);
    state.camera.position.lerp(target, 0.025);
    state.camera.lookAt(0, 0, 0);
  });
  return null;
}

function OpeningSweep({ reducedMotion }) {
  const ref = useRef();
  useFrame((s) => {
    if (!ref.current) return;
    const t = s.clock.elapsedTime;
    if (reducedMotion) { ref.current.material.opacity = 0; return; }
    ref.current.position.x = ((t * 1.8) % 8) - 4;
    ref.current.material.opacity = t < 3.5 ? 0.22 : 0.0;
  });
  return (
    <mesh ref={ref} position={[-4, 0.2, 2.5]} rotation={[0, 0, 0.35]}>
      <planeGeometry args={[1.6, 6]} />
      <meshBasicMaterial color="#9fd2ff" transparent opacity={0.2} blending={THREE.AdditiveBlending} depthWrite={false} />
    </mesh>
  );
}

export default function HeroScene({ reducedMotion = false }) {
  const group = useRef();
  useFrame((s) => {
    if (!group.current) return;
    const t = Math.min(s.clock.elapsedTime / 1.2, 1);
    const ease = 1 - Math.pow(1 - t, 3);
    group.current.scale.setScalar(reducedMotion ? 1 : 0.92 + ease * 0.08);
    group.current.position.y = reducedMotion ? 0 : (1 - ease) * -0.4;
  });

  return (
    <>
      <color attach="background" args={['#081a36']} />
      <fog attach="fog" args={['#081a36', 9, 22]} />
      <ambientLight intensity={0.75} />
      <directionalLight position={[6, 6, 5]} intensity={1.7} color="#f3f7ff" />
      <pointLight position={[-6, 2, 4]} intensity={24} color="#5ea0ff" distance={22} />
      <pointLight position={[5, -2, 3]} intensity={16} color="#8d7cff" distance={20} />
      <pointLight position={[0, 2, 2]} intensity={10} color="#63d6ff" distance={14} />

      <group ref={group}>
        <CareerPathway reducedMotion={reducedMotion} />
        <FloatingShapes />
        <OpeningSweep reducedMotion={reducedMotion} />
      </group>

      <mesh position={[0, -2.4, -1.4]} rotation={[-Math.PI / 2, 0, 0]}>
        <circleGeometry args={[5.2, 80]} />
        <meshBasicMaterial color="#2f5ea8" transparent opacity={0.14} />
      </mesh>
      <mesh position={[0, -2.4, -1.4]} rotation={[-Math.PI / 2, 0, 0]}>
        <ringGeometry args={[2.8, 2.84, 100]} />
        <meshBasicMaterial color="#6ea9ff" transparent opacity={0.3} />
      </mesh>
      <mesh position={[0, -2.4, -1.4]} rotation={[-Math.PI / 2, 0, 0]}>
        <ringGeometry args={[4.1, 4.13, 120]} />
        <meshBasicMaterial color="#557fc0" transparent opacity={0.16} />
      </mesh>

      <CameraRig reducedMotion={reducedMotion} />
    </>
  );
}



