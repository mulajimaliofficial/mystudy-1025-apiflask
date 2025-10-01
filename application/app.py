"""
© 2025 Mulaijm Ali. All rights reserved.
Author: Mulaijm Ali
"""
import os
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from application.config import get_config
from application.graphql.schema import schema


def create_app():
    """
    Factory to create and configure the Flask app.
    """
    # Absolute path for templates
    template_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")
    app = Flask(__name__, template_folder=template_dir)

    # Load configuration
    app.config.from_object(get_config())

    # Enable CORS for all routes
    CORS(app)

    # ----------------------------
    # GraphQL POST endpoint
    # ----------------------------
    @app.route("/graphql", methods=["POST"])
    def graphql():
        data = request.get_json(silent=True)
        if not data or "query" not in data:
            return jsonify({"error": "No query provided"}), 400

        result = schema.execute(
            data.get("query"),
            variables=data.get("variables"),
            context_value={"Authorization": request.headers.get("Authorization")},
        )

        response = {}
        if result.errors:
            response["errors"] = [str(e) for e in result.errors]
        if result.data:
            response["data"] = result.data

        return jsonify(response)

    # ----------------------------
    # GraphiQL IDE endpoint
    # ----------------------------
    @app.route("/graphiql", methods=["GET"])
    def graphiql():
        return render_template("graphiql.html")

    return app


# Create app instance
app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=5000)
