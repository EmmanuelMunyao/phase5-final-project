OPENAPI = {
    "openapi": "3.0.3",
    "info": {
        "title": "Dudu Mbali Pest Control API",
        "version": "1.0.0",
        "description": "REST API for pest-control sites and visits.",
    },
    "servers": [
        {
            "url": "/",
        }
    ],
    "paths": {
        "/api/sites": {
            "get": {
                "summary": "List visible sites",
                "responses": {
                    "200": {
                        "description": "List of sites",
                    },
                    "401": {
                        "description": "Authentication required",
                    },
                },
            },
            "post": {
                "summary": "Create a site",
                "responses": {
                    "201": {
                        "description": "Site created",
                    },
                    "400": {
                        "description": "Invalid request",
                    },
                    "401": {
                        "description": "Authentication required",
                    },
                    "403": {
                        "description": "Customers only",
                    },
                    "422": {
                        "description": "Invalid site data",
                    },
                },
            },
        },
        "/api/sites/{site_id}": {
            "parameters": [
                {
                    "name": "site_id",
                    "in": "path",
                    "required": True,
                    "schema": {
                        "type": "integer",
                    },
                }
            ],
            "get": {
                "summary": "Get a site",
                "responses": {
                    "200": {
                        "description": "Site",
                    },
                    "401": {
                        "description": "Authentication required",
                    },
                    "403": {
                        "description": "Forbidden",
                    },
                    "404": {
                        "description": "Site not found",
                    },
                },
            },
            "patch": {
                "summary": "Update a site",
                "responses": {
                    "200": {
                        "description": "Site updated",
                    },
                    "400": {
                        "description": "Invalid request",
                    },
                    "401": {
                        "description": "Authentication required",
                    },
                    "403": {
                        "description": "Forbidden",
                    },
                    "404": {
                        "description": "Site not found",
                    },
                    "422": {
                        "description": "Invalid site data",
                    },
                },
            },
            "delete": {
                "summary": "Delete a site",
                "responses": {
                    "200": {
                        "description": "Site deleted",
                    },
                    "401": {
                        "description": "Authentication required",
                    },
                    "403": {
                        "description": "Forbidden",
                    },
                    "404": {
                        "description": "Site not found",
                    },
                    "409": {
                        "description": "Site has visits",
                    },
                },
            },
        },
        "/api/sites/{site_id}/visits": {
            "parameters": [
                {
                    "name": "site_id",
                    "in": "path",
                    "required": True,
                    "schema": {
                        "type": "integer",
                    },
                }
            ],
            "get": {
                "summary": "List visits for a site",
                "responses": {
                    "200": {
                        "description": "List of visits",
                    },
                    "401": {
                        "description": "Authentication required",
                    },
                    "403": {
                        "description": "Forbidden",
                    },
                    "404": {
                        "description": "Site not found",
                    },
                },
            },
            "post": {
                "summary": "Create a visit",
                "responses": {
                    "201": {
                        "description": "Visit created",
                    },
                    "400": {
                        "description": "Invalid request",
                    },
                    "401": {
                        "description": "Authentication required",
                    },
                    "403": {
                        "description": "Staff only",
                    },
                    "404": {
                        "description": "Site not found",
                    },
                    "409": {
                        "description": "Too many rooms treated",
                    },
                    "422": {
                        "description": "Unknown pest",
                    },
                },
            },
        },
        "/api/sites/{site_id}/visits/{number}": {
            "parameters": [
                {
                    "name": "site_id",
                    "in": "path",
                    "required": True,
                    "schema": {
                        "type": "integer",
                    },
                },
                {
                    "name": "number",
                    "in": "path",
                    "required": True,
                    "schema": {
                        "type": "integer",
                    },
                },
            ],
            "get": {
                "summary": "Get a visit",
                "responses": {
                    "200": {
                        "description": "Visit",
                    },
                    "401": {
                        "description": "Authentication required",
                    },
                    "403": {
                        "description": "Forbidden",
                    },
                    "404": {
                        "description": "Visit or site not found",
                    },
                },
            },
        },
    },
}