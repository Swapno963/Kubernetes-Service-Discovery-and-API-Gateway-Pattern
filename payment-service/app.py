from flask import Flask
app = Flask(__name__)

@app.route('/payments')
def payments():
    return {
        "service": "payment-service",
        "message": "Hello from Payment Service",
        "status": "running"
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
