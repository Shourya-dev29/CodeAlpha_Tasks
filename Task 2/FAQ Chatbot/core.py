import json
from pathlib import Path
from nltk.tokenize import RegexpTokenizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
DATA=json.loads(Path(__file__).with_name('faqs.json').read_text(encoding='utf-8'))
tokenizer=RegexpTokenizer(r"[a-z0-9]+")
def clean(text): return tokenizer.tokenize(text.lower())
questions=[(q,i) for i,row in enumerate(DATA) for q in [row['question'],*row['aliases']]]
vectorizer=TfidfVectorizer(tokenizer=clean,token_pattern=None,ngram_range=(1,2),sublinear_tf=True)
matrix=vectorizer.fit_transform([q for q,i in questions])
def handle(data):
    question=data['question'].strip()
    if not 1<=len(question)<=500: raise ValueError('Ask a question of 1–500 characters.')
    scores=cosine_similarity(vectorizer.transform([question]),matrix)[0]; best=int(scores.argmax()); score=float(scores[best])
    if score<0.25: return {'answer':'I could not find a reliable FAQ match. Try asking about tasks, GitHub, LinkedIn, submission or contact.','score':round(score,3),'match':None}
    row=DATA[questions[best][1]]
    return {'answer':row['answer'],'score':round(score,3),'match':row['question']}
