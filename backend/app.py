import click
from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from extensions import db
from utils.migrate import add_missing_columns


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    if not app.config["JWT_SECRET_KEY"]:
        raise RuntimeError("JWT_SECRET_KEY is missing. Copy .env.example to .env")

    CORS(app)
    db.init_app(app)

    from models.user import User
    from models.contact import Contact
    from models.location import Location
    from models.sos_event import SOSEvent
    from routes.auth_routes import auth_bp
    from routes.contact_routes import contact_bp
    from routes.location_routes import location_bp
    from routes.sos_routes import sos_bp
    from routes.share_routes import share_bp
    from routes.trip_routes import trip_bp
    from routes.nearby_routes import nearby_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(location_bp)
    app.register_blueprint(sos_bp)
    app.register_blueprint(share_bp)
    app.register_blueprint(trip_bp)
    app.register_blueprint(nearby_bp)

    @app.cli.command("approve-volunteer")
    @click.argument("phone")
    def approve_volunteer(phone):
        user = User.query.filter_by(phone=phone).first()
        if not user:
            raise click.ClickException("No user with that phone")
        user.volunteer_approved = True
        db.session.commit()
        click.echo(f"Approved {user.name}")

    @app.route("/")
    def home():
        return jsonify({"message": "SOS system backend is running"})

    with app.app_context():
        db.create_all()
        add_missing_columns()

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)