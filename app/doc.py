from flask import jsonify

from .openapi import OPENAPI


def register_docs(app):
    @app.get("/api/openapi.json")
    def openapi_json():
        return jsonify(OPENAPI)

    @app.get("/api/docs")
    def docs():
        return """
        <!doctype html>
        <html>
        <head>
            <title>Dudu Mbali API Docs</title>
            <link
                rel="stylesheet"
                href="https://unpkg.com/swagger-ui-dist@5/swagger-ui.css"
            >
        </head>
        <body>
            <div id="swagger-ui"></div>
            <script src="https://unpkg.com/swagger-ui-dist@5/swagger-ui-bundle.js"></script>
            <script>
                window.onload = () => {
                    SwaggerUIBundle({
                        url: "/api/openapi.json",
                        dom_id: "#swagger-ui"
                    });
                };
            </script>
        </body>
        </html>
        """