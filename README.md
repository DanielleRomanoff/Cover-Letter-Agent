cover_letter_agent/
├── app.py                  # Streamlit UI
├── parser/
│   ├── jd_parser.py        # Job description parser
│   └── resume_parser.py    # Resume extractor
├── matcher/
│   └── semantic_matcher.py # Resume–JD alignment scoring
├── composer/
│   ├── letter_writer.py    # Cover letter generator
│   └── tone_modulator.py   # Adjusts tone dynamically
├── templates/
│   ├── base_template.txt   # Executive default
│   └── visionary_template.txt
│   └── collaborative_template.txt
├── utils/
│   ├── text_cleaner.py     # Preprocessing
│   └── ats_optimizer.py    # Keyword injection + scoring
└── requirements.txt        # Dependencies
