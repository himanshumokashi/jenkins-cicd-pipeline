from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Welcome to Devops CI/CD Project!
    <h2>Application Status: Running</h2>
    <p>Deploy using Jenkins CI/CD Pipeline</p>
    <p>Version: 2.0</p>
    """


@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "application": "Devops CI/CD Demo",
        "version": "2.0"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)