"""ETHICALHACK LAB — Flask REST API Application Factory."""

import gzip
import sys
from pathlib import Path

from flask import Flask, jsonify, request
from flask_cors import CORS
from werkzeug.middleware.proxy_fix import ProxyFix

BACKEND_DIR = Path(__file__).resolve().parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from config import Config
from database.db import close_db, connect_sqlite, init_main_schema, init_sqli_sandbox_db
from database.seed_data import seed_database
from routes.admin_routes import admin_bp
from routes.auth_routes import auth_bp
from routes.dashboard_routes import dashboard_bp
from routes.learning_routes import learning_bp
from routes.quiz_routes import quiz_bp
from routes.simulations_routes import sim_bp


def create_app(config_class=Config) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Trust reverse-proxy headers (Render / HTTPS terminator)
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1)

    # Strict CORS with session cookies enabled
    CORS(
        app,
        supports_credentials=True,
        resources={r"/api/*": {"origins": app.config["CORS_ORIGINS"]}},
    )

    # Ensure SQLite databases exist & are initialized on startup
    if not Path(app.config["DATABASE_PATH"]).exists():
        init_main_schema(app.config["DATABASE_PATH"])
        conn = connect_sqlite(app.config["DATABASE_PATH"])
        try:
            seed_database(conn)
        finally:
            conn.close()
    if not Path(app.config["SQLI_SANDBOX_DB_PATH"]).exists():
        init_sqli_sandbox_db(app.config["SQLI_SANDBOX_DB_PATH"])

    app.teardown_appcontext(close_db)

    # Register API blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(learning_bp)
    app.register_blueprint(sim_bp)
    app.register_blueprint(quiz_bp)
    app.register_blueprint(admin_bp)

    # Cacheable read-only educational metadata paths (per-user private cache)
    cacheable_get_paths = {
        "/api/sim/brute-force/meta",
        "/api/sim/phishing/scenarios",
        "/api/sim/sqli/meta",
        "/api/sim/network/devices",
        "/api/sim/malware/content",
    }

    # Security headers, cache headers, and gzip compression for faster API responses
    @app.after_request
    def apply_response_optimizations(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"

        if request.method == "GET" and response.status_code == 200:
            if request.path in cacheable_get_paths:
                response.headers["Cache-Control"] = "private, max-age=120"
            else:
                response.headers.setdefault("Cache-Control", "no-store")

        accept_encoding = request.headers.get("Accept-Encoding", "")
        if (
            "gzip" in accept_encoding.lower()
            and 200 <= response.status_code < 300
            and not response.direct_passthrough
            and "Content-Encoding" not in response.headers
            and response.mimetype == "application/json"
        ):
            payload = response.get_data()
            if len(payload) >= 1024:
                compressed = gzip.compress(payload, compresslevel=5)
                response.set_data(compressed)
                response.headers["Content-Encoding"] = "gzip"
                response.headers["Content-Length"] = str(len(compressed))
                response.headers.add("Vary", "Accept-Encoding")

        return response

    @app.route("/", methods=["GET"])
    def root_index():
        return jsonify({
            "service": "ETHICALHACK LAB API",
            "status": "ok",
            "health": "/api/health",
            "environment": "educational-sandbox",
        })

    @app.route("/api/health", methods=["GET"])
    def health_check():
        return jsonify({
            "status": "ok",
            "platform": "ETHICALHACK LAB",
            "environment": "educational-sandbox",
        })

    # Clean JSON error handlers (never leak stack traces)
    @app.errorhandler(404)
    def not_found(_err):
        return jsonify({"error": "Requested resource was not found."}), 404

    @app.errorhandler(405)
    def method_not_allowed(_err):
        return jsonify({"error": "HTTP method not allowed for this endpoint."}), 405

    @app.errorhandler(413)
    def payload_too_large(_err):
        return jsonify({"error": "Request payload is too large."}), 413

    @app.errorhandler(500)
    def internal_error(_err):
        return jsonify({"error": "An unexpected server error occurred. Please try again."}), 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
