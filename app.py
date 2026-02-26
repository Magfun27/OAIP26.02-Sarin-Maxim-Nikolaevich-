from flask import render_template, Flask, request

app = Flask(__name__)

@app.route('/')
def index():
    try:
        num = float(request.args.get('num', 10))
    except ValueError:
        num = 0

    double = num*2
    message = f"Ваше число {num}, умноженное на 2: {double}"

    try:
        r = float(request.args.get('r', 5))
    except ValueError:
        r = 0

    pi = 3.14
    area = pi * r**2
    circle_message = f"Площадь круга с радиусом {r} равна {area}"

    return render_template(
        'index.html',
        number=double,
        text=message,
        r=r,
        pi=pi,
        area=area,
        circle_message=circle_message
    )
                           
if __name__ == '__main__':
    app.run(debug=True)