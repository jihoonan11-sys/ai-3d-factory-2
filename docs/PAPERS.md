# 논문 조사

**검증 범위:** 제목·학회(또는 arXiv 번호)·코드 저장소·라이선스는 공개 저장소의 파일로 확인했습니다.
**논문 본문은 읽지 않았습니다.** "핵심"과 "한계" 열은 배경지식 요약(`[미확인]`)이며 PHASE 1 이후 본문으로 검증합니다.
학회 칸이 `arXiv YYYY-MM`이면 학회 게재 여부를 확인하지 않은 것입니다.
실행 환경은 따로 적지 않으면 PyTorch + NVIDIA CUDA 전제입니다. `[미확인]`

## Image-to-3D / Single-view Reconstruction
| 논문 | 발표 | 핵심 | 코드 | 라이선스 | 한계 |
|---|---|---|---|---|---|
| Zero-1-to-3 | ICCV 2023 | 시점 조건 확산 | cvlab-columbia/zero123 | MIT(코드) | 시점 간 불일치 |
| TripoSR | arXiv 2024-03 (2403.02151) | 이미지→triplane NeRF (LRM 계열) | VAST-AI-Research/TripoSR | MIT | 가려진 면 추정, 해상도 |
| SF3D | arXiv 2024-08 (2408.00653) | UV 전개·조명 분리 | Stability-AI/stable-fast-3d | Stability Community | 세부 형상 |
| SPAR3D | arXiv 2025-01 (2501.04689) | 점 확산 후 메시 복원 | Stability-AI/stable-point-aware-3d | Stability Community | 점 단계 오차 전파 |
| Pixal3D | SIGGRAPH 2026 | 픽셀 정렬 3D 생성 | TencentARC/Pixal3D | MIT + 제3자 | GPU 요구 |

## Text-to-3D
| 논문 | 발표 | 핵심 | 코드 | 라이선스 | 한계 |
|---|---|---|---|---|---|
| DreamFusion (비공식 구현) | ICLR 2023 [미확인] | Score Distillation Sampling | ashawkey/stable-dreamfusion | Apache-2.0 | 느림, 다면(Janus) 문제 |
| DreamGaussian | arXiv 2023-09 (2309.16653) | SDS + Gaussian + 메시 추출 | dreamgaussian/dreamgaussian | MIT (하위 모듈 별도) | 과포화·거친 표면 |
| Point-E | arXiv 2022-12 | 텍스트→점군 확산 | openai/point-e | MIT | 저해상도 |
| Shap-E | arXiv 2023-05 | 암시적 함수 파라미터 생성 | openai/shap-e | MIT | 품질 낮음 |

## 3D 생성 모델
| 논문 | 발표 | 핵심 | 코드 | 라이선스 | 한계 |
|---|---|---|---|---|---|
| InstantMesh | arXiv 2024-04 | 다시점 확산 + 희소시점 LRM | TencentARC/InstantMesh | Apache-2.0(코드) | 다시점 오류 누적 |
| TRELLIS | arXiv 2024-12 | Structured Latent | microsoft/TRELLIS | MIT + 하위 모듈 | 16GB |
| TripoSG | arXiv 2025-02 | Rectified Flow, SDF | VAST-AI-Research/TripoSG | MIT | 형상만 |
| Step1X-3D | arXiv 2025-05 | 형상 생성 + 텍스처 2단계 | stepfun-ai/Step1X-3D | Apache-2.0 | 제3자 코드 |
| Direct3D-S2 | NeurIPS 2025 | Spatial Sparse Attention | DreamTechAI/Direct3D-S2 | MIT | VRAM |
| TRELLIS.2 | arXiv 2025-12 | O-Voxel sparse 표현 | microsoft/TRELLIS.2 | MIT + 비상업 의존성 | 24GB |

## Multi-view Reconstruction
| 논문 | 발표 | 핵심 | 코드 | 라이선스 | 한계 |
|---|---|---|---|---|---|
| COLMAP (SfM/MVS) | CVPR 2016, ECCV 2016 | 특징 대응·번들 조정 | colmap/colmap | BSD (의존성 별도) | 질감 적은 면, 다수 사진 필요 |
| Wonder3D | CVPR 2024 | normal·색 교차 도메인 확산 | xxlong0/Wonder3D | MIT | 저해상도 6시점 |
| DUSt3R | CVPR 2024 | pointmap 회귀 | naver/dust3r | CC BY-NC-SA | 비상업 |
| MASt3R | ECCV 2024 | 3D 기반 매칭 | naver/mast3r | CC BY-NC-SA | 비상업 |
| VGGT | CVPR 2025 | 순전파로 카메라·깊이·점 추정 | facebookresearch/vggt | VGGT License | 메모리, 라이선스 |

## Depth / Surface Normal
| 논문 | 발표 | 핵심 | 코드 | 라이선스 | 한계 |
|---|---|---|---|---|---|
| MiDaS | arXiv 2019-07 | 혼합 데이터 상대 깊이 | isl-org/MiDaS | MIT | 절대 크기 없음 |
| Depth Anything V2 | arXiv 2024-06 | 합성 데이터 교사-학생 | DepthAnything/Depth-Anything-V2 | 크기별 상이 | 기본은 상대 깊이 |
| Depth Pro | arXiv 2024-10 | 고해상도 metric depth | apple/ml-depth-pro | Apple 자체 | 실환경 크기 오차 |
| MoGe | arXiv 2024-10 (2410.19115) | 단안 점 지도 추정 | microsoft/MoGe | MIT (일부 별도 가능) | 가려진 면 없음 |
| DSINE | CVPR 2024 | 픽셀 ray 귀납 편향 | baegwangbin/DSINE | 비상업 | 비상업 |
| StableNormal | SIGGRAPH Asia 2024 | 확산 분산 감소 | Stable-X/StableNormal | Apache-2.0 | 확산 계산량 |

## Neural Rendering
| 논문 | 발표 | 핵심 | 코드 | 라이선스 | 한계 |
|---|---|---|---|---|---|
| NeRF | ECCV 2020 | 방사 휘도장 볼륨 렌더링 | bmild/nerf | MIT | 느림, 표면 모호 |
| NeuS | arXiv 2021-06 | SDF 볼륨 렌더링 | Totoro97/NeuS | MIT | 장면별 최적화 |
| Instant-NGP | SIGGRAPH 2022 | 다해상도 해시 인코딩 | NVlabs/instant-ngp | NVIDIA 자체 | CUDA 전용 |
| 3D Gaussian Splatting | SIGGRAPH 2023 [미확인] | 비등방 Gaussian 래스터화 | graphdeco-inria/gaussian-splatting | 자체 | 메시 아님 |
| 2D Gaussian Splatting | arXiv 2024-03 | 평면 원반으로 기하 정확도 개선 | hbb1/2d-gaussian-splatting | 자체 | 메시 추출 필요 |

## Geometric Optimization / Mesh Reconstruction
| 논문 | 발표 | 핵심 | 코드 | 라이선스 | 한계 |
|---|---|---|---|---|---|
| Occupancy Networks | CVPR 2019 | 점유 함수 | autonomousvision/occupancy_networks | MIT | 세부 손실 |
| DeepSDF | CVPR 2019 | 연속 SDF | facebookresearch/DeepSDF | MIT | watertight 데이터 필요 |
| Instant Meshes | SIGGRAPH Asia 2015 | 방향장 기반 리메싱 | wjakob/instant-meshes | BSD 계열 | 얇은 구조 |
| nvdiffrec | CVPR 2022 | 미분 렌더링으로 메시·재질 최적화 | NVlabs/nvdiffrec | 비상업 | 비상업, CUDA |
| FlexiCubes | SIGGRAPH 2023 [미확인] | 최적화용 등위면 추출 | nv-tlabs/FlexiCubes | Apache-2.0 | 격자 해상도 |
| nvdiffrast (도구) | arXiv 2020-11 | 미분 가능 래스터화 | NVlabs/nvdiffrast | 비상업(현 main) | CUDA/GL 필요 |
