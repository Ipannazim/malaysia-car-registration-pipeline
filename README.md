# malaysia-car-registration-pipeline
malaysia-car-registration-pipeline/
├── README.md
├── .gitignore
├── .env.example
├── requirements.txt
├── data/            (downloaded files, NOT committed)
├── sql/
│   ├── 01_create_schemas.sql
│   ├── 02_create_raw_tables.sql
│   ├── 03_clean.sql
│   └── 04_analytics.sql
├── src/
│   ├── ingest.py
│   ├── load.py
│   ├── checks.py
│   └── run_pipeline.py
├── powerbi/
└── docs/            (architecture diagram, decisions log)
