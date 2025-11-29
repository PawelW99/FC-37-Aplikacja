from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

# Importujemy naszą prostą klasę z pliku Property.py
from Property import Property

app = Flask(__name__)
# Zmieniamy nazwę pliku bazy danych na properties.db
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///properties.db'
db = SQLAlchemy(app)

property_list = []


# Definicja tabeli w bazie danych (SQLAlchemy)
class PropertyDb(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    address = db.Column(db.String(100), unique=False, nullable=False)
    city = db.Column(db.String(50), unique=False, nullable=False)
    price = db.Column(db.Integer, unique=False, nullable=False)
    sq_meters = db.Column(db.Integer, unique=False, nullable=False)


@app.route('/')
def main_page():
    # Czyścimy listę i wypełniamy ją na nowo danymi z bazy (tak jak w przykładzie mentora)
    property_list.clear()

    # Pobieramy wszystko z bazy danych
    for prop in db.session.query(PropertyDb).all():
        # Tworzymy obiekty naszej prostej klasy Property i dodajemy do listy
        property_list.append(Property(prop.address, prop.city, prop.price, prop.sq_meters))

    return render_template("index.html", property_list=property_list, size=len(property_list))


@app.route('/add_property', methods=["POST"])
def get_data():
    # Pobieramy dane z formularza (names muszą się zgadzać z HTMLem)
    address = request.form["form_address"]
    city = request.form["form_city"]
    price = request.form["form_price"]
    sq_meters = request.form["form_sq_meters"]

    print(f"Dodawanie: {address}, {city}, {price}, {sq_meters}")

    # Tworzymy wpis w bazie danych
    new_property = PropertyDb(
        address=address,
        city=city,
        price=price,
        sq_meters=sq_meters
    )

    # Zapisujemy do bazy
    db.session.add(new_property)
    db.session.commit()

    return redirect("/")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)