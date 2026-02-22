from flask import Blueprint, render_template, request, redirect, url_for
from models import db, Car
from flask import abort

cars_bp = Blueprint("cars", __name__, url_prefix="/cars")


@cars_bp.get("/")
def cars_list():
    cars = Car.query.order_by(Car.id.asc()).all()
    return render_template("cars/index.html", cars=cars)


@cars_bp.get("/search")
def cars_search():
    car_name = (request.args.get("car_name") or "").strip()
    cars = []

    if car_name:
        cars = (
            Car.query
            .filter(
                (Car.name.ilike(f"{car_name}%")) |   # startswith
                (Car.name.ilike(f"%{car_name}%"))    # contains
            )
            .order_by(Car.id.asc())
            .all()
        )

    return render_template("cars/search.html", cars=cars, car_name=car_name)


@cars_bp.get("/new")
def car_new_form():
    return render_template("cars/new.html")


@cars_bp.post("/new")
def car_new_post():
    name = (request.form.get("name") or "").strip()
    year_raw = (request.form.get("year") or "").strip()


from flask import abort

@cars_bp.get("/<int:car_id>/edit")
def car_edit_form(car_id: int):
    car = Car.query.get(car_id)
    if not car:
        abort(404)
    return render_template("cars/edit.html", car=car)


@cars_bp.post("/<int:car_id>/edit")
def car_edit_post(car_id: int):
    car = Car.query.get(car_id)
    if not car:
        abort(404)

    name = (request.form.get("name") or "").strip()
    year_raw = (request.form.get("year") or "").strip()

    if not name or not year_raw.isdigit():
        return render_template("cars/edit.html", car=car, error="Введите корректные name и year")

    car.name = name
    car.year = int(year_raw)
    db.session.commit()

    return redirect(url_for("cars.cars_list"))


@cars_bp.post("/<int:car_id>/delete")
def car_delete(car_id: int):
    car = Car.query.get(car_id)
    if not car:
        abort(404)

    db.session.delete(car)
    db.session.commit()
    return redirect(url_for("cars.cars_list"))

