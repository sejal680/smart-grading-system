# Smart Grading System (Ultra-Minimal)

A minimal AI short-answer grading system using Flask + Scikit-learn (TF-IDF + cosine similarity) and a simple HTML UI.

## Run locally
```bash
pip install -r requirements.txt
python server.py
```
Then open `client.html` in your browser.

## API
`POST /api/grade` with JSON:
```json
{ "reference": "correct answer", "student": "student answer" }
```
Response:
```json
{ "score": 0.87, "percent": 87.0 }
```
