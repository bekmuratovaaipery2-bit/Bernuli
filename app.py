from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/calculate1', methods=['POST'])
def calculate1():
    num_products = int(request.form.get('num1', 0))
    probability = float(request.form.get('prob1', 0))
    success_count = round(num_products * probability)
    failure_count = num_products - success_count

    return render_template('result.html',
                           success_count=success_count,
                           failure_count=failure_count,
                           total=num_products,
                           probability=probability)

@app.route('/calculate2', methods=['POST'])
def calculate2():
    num_products = int(request.form.get('num2', 0))
    probability = float(request.form.get('prob2', 0))
    success_count = round(num_products * probability)
    failure_count = num_products - success_count

    return render_template('result2.html',
                           success_count=success_count,
                           failure_count=failure_count,
                           total=num_products,
                           probability=probability)

if __name__ == '__main__':
    app.run(debug=True)
