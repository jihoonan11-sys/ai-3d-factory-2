# AI 모델 비교

표기는 README를 참고하세요. VRAM은 각 저장소가 밝힌 값이며 **우리가 측정한 값이 아닙니다.**
품질은 동일 조건의 독립 비교를 확인하지 못해 순위를 매기지 않습니다.

## 입출력과 계산 요구량

| 모델 | 이미지 | 텍스트 | 출력 | 요구량 | 출처 |
|---|---|---|---|---|---|
| TripoSR | 1장 | 없음 | 메시 (기본 OBJ, 정점 색·텍스처 선택) | 약 6GB, CUDA 없으면 CPU로 전환하는 코드 있음 | [원문] |
| SF3D | 1장 | 없음 | GLB (UV 텍스처) | 약 6GB, CPU 지원 | [원문] |
| SPAR3D | 1장 | 없음 | GLB | 기본 10.5GB, 저VRAM 약 7GB, CPU는 매우 느림 (README 안에 6GB 표기도 있어 불일치) | [원문] |
| TripoSG | 1장 (스케치+텍스트 변형 있음) | 변형 모델만 | 형상 메시 | CUDA, 8GB 이상 | [원문] |
| TRELLIS | 1장 | 있음 (base/large/xlarge) | 메시, 3D Gaussian, Radiance Field, GLB | 16GB 이상, Linux에서만 시험 | [웹] |
| TRELLIS.2 | 1장 | 없음 (확인한 범위) | PBR GLB | 24GB 이상, Linux, A100/H100에서 검증 | [원문] |
| InstantMesh | 1장 | 없음 | OBJ (정점 색 또는 텍스처) | VRAM 수치 미기재 | [웹] |
| Wonder3D | 1장 | 없음 | 6시점 normal·색 이미지 → 별도 최적화로 메시 | VRAM 수치 미기재 | [원문]+[웹] |
| Direct3D-S2 | 1장 | 없음 | 형상 메시 | 512³ 10GB 이상, 1024³ 약 24GB | [원문] |
| Step1X-3D | 1장 | 없음 | 메시+텍스처 | README에 표 있음 (값 미정리) | [원문] |
| Pixal3D (SIGGRAPH 2026) | 1장, 다시점 옵션 | 없음 | GLB | NVIDIA CUDA 필요, 저VRAM 모드 있음, 수치 미기재 | [원문]+[웹] |
| Hi3D v1.0 (2026-10) | 이미지 + 거친 메시 정제 | 없음 | 형상 메시만 | Linux, NVIDIA GPU 필수, CPU 불가 | [원문] |

텍스트 입력은 TRELLIS 저장소도 "텍스트 → 이미지 → 3D" 방식을 더 권장합니다. [웹]

## 장단점

| 모델 | 장점 | 단점 |
|---|---|---|
| TripoSR | 코드·가중치 MIT, 가볍고 구조가 단순, CPU 경로 있음 | 2024년 초 모델, 뒷면·세부 형상 한계 예상 [미확인] |
| SF3D | GLB·UV 직접 출력, 6GB | Stability 커뮤니티 라이선스(매출 조건), 가중치 접근 동의 필요 [미확인] |
| SPAR3D | 점군을 중간 표현으로 사용 | 위와 같은 라이선스, 더 큰 VRAM |
| TripoSG | MIT, 형상 중심 고품질 지향, 8GB | 텍스처 없음, 데모 배경 제거 모델은 비상업 |
| TRELLIS | 텍스트·이미지, 다양한 표현 | 16GB, 부속 모듈별 라이선스 |
| TRELLIS.2 | PBR 재질, 복잡한 위상 대응 | 24GB, 비상업 라이선스 의존성 |
| InstantMesh | 다시점→재구성 구조라 실험에 유리 | Zero123++ 가중치 CC-BY-NC 4.0 |
| Wonder3D | normal을 함께 생성해 기하 실험에 유용 | 256×256 입력, 6시점, 장면별 최적화 필요 |
| Direct3D-S2 | 고해상도 sparse 표현 | VRAM 요구 큼 |
| Step1X-3D | Apache-2.0 | 텍스처 베이커가 Hunyuan3D 2.0 코드 재사용 → 해당 부분 제외 필요 |
| Pixal3D | 입력 픽셀과 3D 정렬을 노린 최신 연구 | 고성능 GPU 필요, 제3자 구성요소 조건 확인 필요 |
| Hi3D | 거친 메시의 정제 연구에 참고 | 자체 라이선스(규모 제한·표시 의무) |

## 제외
- **Hunyuan3D 계열**: 라이선스 사용 지역에서 대한민국, EU, 영국이 빠집니다. [웹] (Hunyuan3D-2 LICENSE)
  - TripoSG의 `triposg/flashvdm/`(기본 꺼짐), Step1X-3D의 래스터라이저, Hi3D의 선택 예제에도 Hunyuan 코드가 관련됩니다. 사용하지 않습니다. [원문]
