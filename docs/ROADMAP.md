# 로드맵과 위험

## 단계
| 단계 | 내용 | 완료 조건 |
|---|---|---|
| 0 | 연구·설계·저장소 | 문서 작성 (완료) |
| 1 | 평가 도구 + TripoSR 실행 가능성 확인 | 아래 참조 |
| 2 | 기준선 측정 (객체 10개 이상) | 객체별 지표 표 |
| 3 | 후처리 가설 실험, 텍스트→이미지 연결 검토 | 기준선 대비 개선 여부 |
| 4 | 더 강한 생성기 비교 (TripoSG 등) | GPU 확보가 전제 |

## PHASE 1 계획
진행 상황: 1번 완료(저장소 생성, `test.yml` 실행 성공 `[실행]`), 2번 완료(클라우드와 GitHub Actions에서 pytest 13개 통과 `[실행]`), 3번은 파일 작성만 완료, 4·5번 미실행. TripoSR 추론은 `미검증`.

1. GitHub 저장소 생성·연결, `.github/workflows/test.yml`
2. `evaluate.py`, `analyze.py`, `io.py`(GLB 출력)와 단위 테스트 (모델 불필요)
3. `inference.yml`: 수동 실행, Python 3.10, CPU용 PyTorch, TripoSR 커밋 고정
4. 직접 만든 회색 배경 이미지 1장으로 `--model-save-format glb` 추론하고 GLB를 Actions artifact로 저장
5. 실행 시간·최대 메모리·재로딩 결과 기록

**통과 조건:** Actions에서 GLB가 생성되고 재로딩됨.
**실패 시:** 원인을 기록하고 SF3D(CPU 지원)를 라이선스 확인 후 검토. 임의로 다음 단계에 가지 않습니다.

## 해결되지 않은 위험
1. **GPU 없음.** Claude 클라우드에는 GPU가 없습니다 `[실행]`. GitHub 표준 러너에도 없고, GPU 러너는 조직·기업 플랜용 유료 기능입니다 `[웹]`.
2. **가중치 접근.** Claude 클라우드는 huggingface.co와 arxiv.org 접속이 차단됩니다 `[실행]`. Actions에서는 될 것으로 예상하나 `미검증`.
3. **CPU 추론.** TripoSR의 CPU 전환 코드는 있으나 `[원문]`, 시간과 메모리는 `미검증`.
4. **설치 호환성.** TripoSR은 `transformers==4.35.0`, `Pillow==10.1.0`을 고정하고 `torchmcubes`를 빌드합니다 `[원문]`. 최신 Python에서 실패할 수 있어 3.10을 씁니다 `[미확인]`.
5. **배경 제거 모델.** `rembg`가 내려받는 가중치 라이선스는 `미확인`. PHASE 1은 `--no-remove-bg`를 사용하며, 이 옵션은 전경 크기를 맞춘 **회색 배경 RGB 이미지**를 요구합니다 `[원문: run.py]`. 입력 이미지를 그렇게 만듭니다. `rembg`는 의존성 목록에 있어 설치는 됩니다.
6. **라이선스 변동.** 저장소 조건은 바뀔 수 있어 커밋을 고정하고 다시 확인합니다.
7. **품질 상한.** 단일 이미지에는 뒷면 정보가 없어 "정확한 복원"에는 원리적 한계가 있습니다. 다시점 입력을 장기 과제로 둡니다.
8. **논문 본문 미검토.** PAPERS.md의 알고리즘·한계 요약은 검증 전입니다.

## 러너 사양 `[웹]`
공개 저장소 Linux 표준 러너: 4 vCPU, 16GB RAM, 14GB SSD, 무료. 비공개 저장소: 2 vCPU, 8GB, 무료 사용량 이후 과금.
출처: https://docs.github.com/en/actions/reference/runners/github-hosted-runners
