from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/')
def home():
    return 'Healthcare DevSecOps System - Secure Pipeline'

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'system': 'Healthcare DevSecOps'})

@app.route('/patient')
def patient():
    return jsonify({'message': 'Patient data protected by DevSecOps'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
