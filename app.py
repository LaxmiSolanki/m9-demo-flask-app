from flask import Flask, jsonify
app = Flask(__name__)
@app.get('/')
def home():
    return '<h1>AI DevOps Platform</h1><p>Flask application deployed successfully by M9.</p>'
@app.get('/health')
def health():
    return jsonify(status='healthy')
