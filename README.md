# AI 3D Factory 2.0

이미지와 텍스트로부터 고품질 3D 모델(GLB)을 만드는 방법을 연구하는 프로젝트입니다.
목표는 기존 AI 모델을 연결하는 데 그치지 않고, 기하 알고리즘을 실험해 형상 생성·복원 품질을 **측정 가능하게** 개선하는 것입니다.

## 현재 상태: PHASE 0 완료, PHASE 1 진행 중

| 항목 | 상태 |
|---|---|
| 조사 문서, 아키텍처, 평가 계획 | 작성됨 |
| 3D 생성 모델 실행 | **하지 않음** |
| 3D 생성 코드 | **없음** (TripoSR 실행 워크플로만 작성, `미검증`) |
| 메시 분석·평가·GLB 출력 도구 | 클라우드에서 테스트 13개 통과 `[실행]` |
| GitHub Actions `test` | 커밋 `456ebee`에서 Push·Pull Request 이벤트 각각 성공, 각각 테스트 13개 통과 `[Actions]` |
| 평가 지표 노이즈 실험 | 실행됨 (`experiments/`) |

## 개발 환경 원칙
- Claude 웹과 GitHub만 사용합니다. 사용자 PC 설치·터미널 작업은 요구하지 않습니다.
- 모델 가중치와 저작권 자료는 저장소에 올리지 않습니다.
- 실행하지 않은 기능은 완료로 표시하지 않습니다.

## 검증 상태 표기
| 표기 | 뜻 |
|---|---|
| `[원문]` | 2026-12-25에 공개 저장소의 README/LICENSE 파일을 직접 내려받아 확인 |
| `[웹]` | 웹 페이지의 저장된 사본 요약으로 확인 (원문 전체를 읽은 것은 아님) |
| `[실행]` | Claude 클라우드 환경에서 실제 실행 |
| `[Actions]` | GitHub Actions에서 실제 실행 |
| `[미확인]` | 배경지식 또는 추론. 사용 전에 재확인 필요 |

## 사용법 (클라우드 환경 기준)
```
pip install -r requirements-dev.txt
pytest
python -m factory check model.obj --glb model.glb
python -m factory compare reference.glb predicted.glb
```
`compare`는 두 메시가 같은 좌표계에 있어야 합니다. 정렬 기능은 아직 없습니다.

## 문서
- [논문 조사](docs/PAPERS.md)
- [AI 모델 비교](docs/MODELS.md)
- [라이선스 검토](docs/LICENSE_REVIEW.md)
- [아키텍처](docs/ARCHITECTURE.md)
- [평가 체계](docs/EVALUATION.md)
- [테스트 전략](docs/TEST_STRATEGY.md)
- [로드맵·위험](docs/ROADMAP.md)
- [기여 방법](CONTRIBUTING.md)
