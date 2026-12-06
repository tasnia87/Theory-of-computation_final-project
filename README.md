# DFA requirement validator
Run `python evaluate.py` from this directory (standard library only). For the optional UI, install `pip install -r requirements.txt` and run `streamlit run app.py`.
The DFA recognizes C?SMAOT? over classified tokens. The classifier uses a restricted subject and verb vocabulary and simple phrase heuristics. Evaluation uses synthetic template-derived examples, not independent real-world requirements. Object and condition semantics are not validated. The UI source is provided but has not been browser-tested.
