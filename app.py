import React, { Suspense } from 'react'
import { Canvas } from '@react-three/fiber'
import { OrbitControls, Stars, SoftShadows, Environment, ContactShadows } from '@react-three/drei'

// 1. 마을의 구성 요소 (테스트용 간단한 상자/구체)
function VillageElement({ position, color, name }) {
  return (
    <mesh position={position} castShadow>
      <boxGeometry args={[1, 1, 1]} />
      <meshStandardMaterial color={color} />
    </mesh>
  )
}

// 2. 메인 씬(Scene) 구성
function Scene() {
  return (
    <>
      {/* 조명 설정: 따뜻한 느낌을 위해 부드러운 색상 사용 */}
      <ambientLight intensity={0.5} />
      <pointLight position={[10, 10, 10]} intensity={1.5} color="#ffccaa" castShadow />
      <spotLight position={[-10, 15, 10]} angle={0.3} penumbra={1} intensity={2} color="#ffffff" />

      {/* 배경: 은은한 별빛 또는 부드러운 하늘 */}
      <Stars radius={100} depth={50} factor={4} saturation={0} fade speed={1} />
      
      {/* 바닥: 마을의 땅 */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[20, 20]} />
        <meshStandardMaterial color="#e0e7e1" /> {/* 연한 녹색 톤 */}
      </mesh>

      {/* 테스트용 오브젝트들 */}
      <VillageElement position={[0, 0.5, 0]} color="#8d6e63" name="House" />
      <VillageElement position={[2, 0.5, -2]} color="#d4e157" name="Tree" />
      <VillageElement position={[-2, 0.5, 2]} color="#ffab91" name="Flower" />

      {/* 그림자 및 환경 설정 */}
      <ContactShadows position={[0, 0, 0]} opacity={0.4} scale={20} blur={2} far={4.5} />
      <Environment preset="forest" />
      
      {/* 카메라 조작 (개발 중에는 마우스로 돌려봐야 함) */}
      <OrbitControls makeDefault />
    </>
  )
}

// 3. 앱 메인 컴포넌트
export default function App() {
  return (
    <div style={{ width: '100vw', height: '100vh', background: '#FDFBF7' }}>
      <Canvas shadows camera={{ position: [5, 5, 5], fov: 45 }}>
        <Suspense fallback={null}>
          <Scene />
        </Suspense>
      </Canvas>
      
      {/* 2D UI 레이어 (나중에 여기에 버튼을 배치합니다) */}
      <div style={{
        position: 'absolute', 
        top: '20px', 
        left: '20px', 
        pointerEvents: 'none',
        fontFamily: 'sans-serif'
      }}>
        <h1 style={{ color: '#7D9D81', margin: 0 }}>마음이 자라는 작은 마을</h1>
        <p style={{ color: '#aaa' }}>(3D 엔진 작동 확인 중...)</p>
      </div>
    </div>
  )
}
