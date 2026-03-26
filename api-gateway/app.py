from flask import Flask
import requests

app = Flask(__name__)

ORDER_SERVICE_URL = "http://order-service:8000"
PAYMENT_SERVICE_URL = "http://payment-service:8000"

@app.route('/api/orders')
def get_orders():
    try:
        response = requests.get(f"{ORDER_SERVICE_URL}/orders")
        return {
            "gateway": "api-gateway",
            "backend_response": response.json()
        }
    except Exception as e:
        return {"error": str(e)}, 500

@app.route('/api/payments')
def get_payments():
    try:
        response = requests.get(f"{PAYMENT_SERVICE_URL}/payments")
        return {
            "gateway": "api-gateway",
            "backend_response": response.json()
        }
    except Exception as e:
        return {"error": str(e)}, 500

@app.route('/health')
def health():
    return {"status": "healthy"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
