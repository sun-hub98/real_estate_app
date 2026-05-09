from models.message import Message
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models.user import db, User
from models.property import Property
import os

app = Flask(__name__)
app.config["SECRET_KEY"] = "realestate123"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///realestate.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["UPLOAD_FOLDER"] = "static/images"
os.makedirs("static/images", exist_ok=True)

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


@app.route("/")
def index():
    search = request.args.get("search", "")
    location = request.args.get("location", "")
    max_price = request.args.get("max_price", "")
    property_type = request.args.get("property_type", "")

    query = Property.query.filter_by(status="approved")

    if search:
        query = query.filter(Property.title.ilike(f"%{search}%"))
    if location:
        query = query.filter(Property.location.ilike(f"%{location}%"))
    if max_price:
        query = query.filter(Property.price <= int(max_price))
    if property_type:
        query = query.filter_by(property_type=property_type)

    properties = query.all()
    return render_template("index.html", properties=properties, search=search,
                           location=location, max_price=max_price,
                           property_type=property_type)


@app.route("/property/<int:prop_id>")
def property_detail(prop_id):
    prop = db.session.get(Property, prop_id)
    return render_template("property_detail.html", prop=prop)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        role = request.form["role"]

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Email already exists!")
            return redirect(url_for("register"))

        user = User(name=name, email=email, role=role)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash("Account created! Please login.")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("index"))
        flash("Invalid email or password!")

    return render_template("login.html")


@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))


@app.route("/add", methods=["GET", "POST"])
@login_required
def add():
    if request.method == "POST":
        title = request.form["title"]
        price = int(request.form["price"])
        location = request.form["location"]
        description = request.form["description"]
        bedrooms = int(request.form["bedrooms"])
        property_type = request.form["property_type"]

        image = request.files.get("image")
        image_filename = "default.jpg"
        if image and image.filename != "":
            image_filename = image.filename
            image.save(os.path.join(app.config["UPLOAD_FOLDER"], image_filename))

        prop = Property(
            title=title,
            price=price,
            location=location,
            owner_id=current_user.id,
            description=description,
            bedrooms=bedrooms,
            property_type=property_type,
            image=image_filename
        )
        db.session.add(prop)
        db.session.commit()
        flash("Property added successfully!")
        return redirect(url_for("index"))

    return render_template("add_property.html")


@app.route("/approve", methods=["GET", "POST"])
@login_required
def approve():
    if current_user.role != "admin":
        flash("Access denied! Admins only.")
        return redirect(url_for("index"))

    if request.method == "POST":
        prop_id = int(request.form["prop_id"])
        prop = db.session.get(Property, prop_id)
        if prop:
            prop.status = "approved"
            db.session.commit()
            flash("Property approved!")
        return redirect(url_for("approve"))

    properties = Property.query.filter_by(status="pending").all()
    return render_template("approve.html", properties=properties)


@app.route("/favorite/<int:prop_id>")
@login_required
def favorite(prop_id):
    prop = db.session.get(Property, prop_id)
    if prop:
        flash(f"{prop.title} added to favorites!")
    return redirect(url_for("index"))



@app.route("/send_message/<int:prop_id>/<int:receiver_id>", methods=["GET", "POST"])
@login_required
def send_message(prop_id, receiver_id):
    prop = db.session.get(Property, prop_id)
    receiver = db.session.get(User, receiver_id)

    if request.method == "POST":
        content = request.form["content"]
        message = Message(
            sender_id=current_user.id,
            receiver_id=receiver_id,
            property_id=prop_id,
            content=content
        )
        db.session.add(message)
        db.session.commit()
        flash("Message sent successfully!")
        return redirect(url_for("property_detail", prop_id=prop_id))

    return render_template("send_message.html", prop=prop, receiver=receiver)


@app.route("/inbox")
@login_required
def inbox():
    messages = Message.query.filter_by(
        receiver_id=current_user.id
    ).order_by(Message.created_at.desc()).all()

    for message in messages:
        message.is_read = True
    db.session.commit()

    unread_count = Message.query.filter_by(
        receiver_id=current_user.id,
        is_read=False
    ).count()

    return render_template("inbox.html", messages=messages, unread_count=unread_count)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)