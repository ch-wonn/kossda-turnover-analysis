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

## 공개하지 않는 이유

- 잡코리아 게시글·답변 원문: 이용·재배포 조건과 개인정보 보호 고려
- 원문에서 파생된 중간 파일: 원문 복원이 가능한 텍스트 포함
- KLIPS 원자료·전처리 테이블: 원 배포처의 이용 조건 준수

`industry_code_mapping.csv`는 노동패널 산업코드와 산업명이 담긴 수동 매핑의 입력 테이블입니다. `klips_analysis_table.csv`는 팀의 별도 노동패널 전처리 결과이며, 이 저장소의 코드만으로 생성되지 않습니다.

