from flask import Flask, request, jsonify

app = Flask(__name__)

# Home route
@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "message": "Welcome to the Math API",
        "usage": {
            "GET Example": "/calculate?a=10&b=5&operation=add",
            "POST Example": {
                "url": "/calculate",
                "method": "POST",
                "body": {
                    "a": 10,
                    "b": 5,
                    "operation": "multiply"
                }
            }
        }
    })

# Route for mathematical operations
@app.route('/calculate', methods=['GET', 'POST'])
def calculate():
    try:
        # Handle GET or POST requests
        if request.method == 'GET':
            a = request.args.get('a', type=float)
            b = request.args.get('b', type=float)
            operation = request.args.get('operation', type=str)
        else:  # POST
            data = request.get_json()
            a = float(data.get('a'))
            b = float(data.get('b'))
            operation = data.get('operation')

        # Validate inputs
        if a is None or b is None or not operation:
            return jsonify({"error": "Please provide a, b, and operation"}), 400

        # Perform operations (case-sensitive now)
        if operation == 'add':
            result = a + b
        elif operation == 'subtract':
            result = a - b
        elif operation == 'multiply':
            result = a * b
        elif operation == 'divide':
            if b == 0:
                return jsonify({"error": "Division by zero is not allowed"}), 400
            result = a / b
        else:
            return jsonify({
                "error": "Invalid operation. Use add, subtract, multiply, or divide"
            }), 400

        return jsonify({
            "a": a,
            "b": b,
            "operation": operation,  # No .lower() used here
            "result": result
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
