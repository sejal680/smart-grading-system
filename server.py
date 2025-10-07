from flask import Flask, request, jsonify
from flask_cors import CORS
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
CORS(app)

@app.route('/api/grade', methods=['POST'])
def grade():
    data = request.get_json(force=True)
    ref, stu = data.get('reference', '').strip(), data.get('student', '').strip()
    if not ref or not stu:
        return jsonify({'error': 'Both reference and student answers are required.'}), 400
    vect = TfidfVectorizer().fit([ref, stu])
    tfidf = vect.transform([ref, stu])
    score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    return jsonify({'score': round(score, 3), 'percent': round(score * 100, 1)})

if __name__ == '__main__':
    app.run(debug=True)
