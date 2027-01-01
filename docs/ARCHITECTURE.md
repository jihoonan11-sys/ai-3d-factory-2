# 아키텍처

구현됨: `factory/io.py`(입력 검사·GLB 출력), `analyze.py`, `evaluate.py`. 생성기·후처리는 설계안입니다.

```
입력(이미지 | 텍스트)
  → 입력 분석   : 형식·크기 검사, 배경(alpha) 확인
  → 3D 생성     : 생성기 1개 (텍스트는 먼저 이미지로 변환)
  → 기하 분석   : watertight, 연결 요소, 퇴화면, 면 수
  → 후처리      : 한 번에 하나씩 켜고 끌 수 있는 함수들
  → 평가        : 기준 형상이 있으면 수치 비교
  → GLB 출력    : 저장 후 재로딩 검사
```

## 원칙
- 순수 Python 함수와 CLI 하나로 시작합니다. 웹 서버, 작업 큐, 플러그인 시스템은 필요해질 때 추가합니다.
- 생성기의 약속은 하나입니다: `generate(image_path) -> trimesh.Trimesh`
- 생성과 후처리를 분리합니다. 생성 결과(raw)를 저장해 두면 **GPU 없이도** 후처리 알고리즘을 반복 실험할 수 있습니다.
- 모든 실행은 입력 해시, 모델 버전, seed, 설정, 지표를 JSON으로 남깁니다.

## 구조 (`postprocess.py`, `generators/`는 예정)
```
factory/    io.py  analyze.py  evaluate.py  __main__.py  (postprocess.py 예정)
factory/generators/  base.py  triposr.py
tests/      experiments/   docs/
.github/workflows/  test.yml  inference.yml
```

## 실행 위치
| 작업 | 위치 |
|---|---|
| 분석·후처리·평가, 단위 테스트 | Claude 클라우드, GitHub Actions |
| 모델 추론 (CPU 시도) | GitHub Actions |
| GPU 추론 | 현재 방법 없음 (ROADMAP 위험 1) |

## 연구 가설 후보 (개선을 시도할 지점)
1. 마칭 큐브 해상도·임계값 조정이 정확도에 미치는 영향
2. 특징 보존 평활화(Taubin, bilateral normal filtering)와 단순 평활화 비교
3. 추정 normal·실루엣을 이용한 정점 최적화
4. 대칭성 제약으로 가려진 면 보정

각 가설은 "후처리 없음" 기준선과 비교해 좋아진 경우만 채택합니다.
