# Data guide

이 저장소에는 원문 데이터와 중간 산출물을 포함하지 않습니다. 노트북을 실행하려면 아래 구조에 맞춰 데이터를 별도로 준비해야 합니다.

```text
data/
├── raw/
│   └── jobkorea_posts_page_merged.json
├── interim/
│   ├── posts.csv
│   └── comments.csv
├── processed/
│   ├── posts_tag_tokenized.csv
│   ├── posts_tag_turnover_causes.csv
│   ├── posts_with_turnover_intent_score.csv
│   ├── posts_turnover_intent_scores.csv
│   ├── text_analysis_merged.csv
│   ├── job_tags_enriched.csv
│   ├── industry_mapping.csv
│   └── integrated_industry_data.csv
└── external/
    ├── stopwords.csv
    ├── industry_code_mapping.csv
    └── klips_analysis_table.csv
```

## 실행 시 유의사항

- 노트북은 `notebooks/`를 작업 디렉터리로 가정하며, `data/raw/`, `data/interim/`, `data/processed/`, `data/external/` 디렉터리를 미리 준비해야 합니다.
- [크롤러](../src/jobkorea_crawler.py)는 한 실행의 시작 페이지와 최대 수집 건수를 `run(start_page=..., target_count=..., output_path=...)`으로 지정할 수 있습니다. 실행이 완료된 시점에 지정한 JSON 파일을 저장합니다.
- 당시에는 구간마다 별도 출력 파일을 지정해 완료 결과를 보존하고 실패 구간만 다시 실행한 뒤 JSON을 병합했습니다. 공개 코드에는 자동 체크포인트 복구나 구간 병합 도구가 포함되어 있지 않습니다. 동일한 출력 경로를 사용하면 파일이 덮어써질 수 있습니다.
- 크롤러 기본 출력명은 `jobkorea_posts.json`입니다. 노트북 01은 병합된 `jobkorea_posts_page_merged.json`을 입력으로 기대합니다. 저장소에 실제 입력 데이터는 없으므로 별도 준비가 필요합니다.
- 크롤링은 2025년 당시 사이트 구조를 기준으로 작성했습니다. 현재 실행 가능 여부를 검증하지 않았으며, 재수집 전 서비스 이용조건·요청 범위를 확인해야 합니다.

## 공개하지 않는 이유

- 잡코리아 게시글·답변 원문: 이용·재배포 조건과 개인정보 보호 고려
- 원문에서 파생된 중간 파일: 원문 복원이 가능한 텍스트 포함
- KLIPS 원자료·전처리 테이블: 원 배포처의 이용 조건 준수

`industry_code_mapping.csv`는 노동패널 산업코드와 산업명이 담긴 수동 매핑의 입력 테이블입니다. `klips_analysis_table.csv`는 팀의 별도 노동패널 전처리 결과이며, 이 저장소의 코드만으로 생성되지 않습니다.

