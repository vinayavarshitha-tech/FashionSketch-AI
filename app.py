
import os
import sys
import logging
import importlib.util
from pathlib import Path

from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    send_from_directory
)

from model.generate import (
    generate_fashion_sketch,
    ModelUnavailableError
)

# Project folders
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "static" / "generated"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Flask configuration
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

logging.basicConfig(level=logging.INFO)

# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Generate fashion sketch
@app.route("/generate", methods=["POST"])
def generate():
    try:
        data = request.get_json(silent=True) or {}

        description = (data.get("description") or "").strip()

        if not description:
            return jsonify({
                "error": "Please describe the fashion design first."
            }), 400

        options = {
            "category": data.get("category", "Dress"),
            "style": data.get("style", "Pencil sketch"),
            "fabric": data.get("fabric", "Cotton"),
            "sleeves": data.get("sleeves", "Full sleeves"),
            "neckline": data.get("neckline", "Round neck"),
            "color": data.get("color", "Black and white"),
            "pattern": data.get("pattern", "Plain")
        }

        app.logger.info("Starting image generation")
        app.logger.info("Python executable: %s", sys.executable)

        if importlib.util.find_spec("torch") is None:
            raise RuntimeError(
                "PyTorch is not installed in this Python environment: "
                + sys.executable
            )

        result = generate_fashion_sketch(
            description,
            options,
            str(OUTPUT_DIR)
        )

        return jsonify(result), 200

    except ModelUnavailableError as error:
        app.logger.exception("Model generation error")
        return jsonify({"error": str(error)}), 503

    except Exception as error:
        app.logger.exception("Unexpected generation error")
        return jsonify({
            "error": str(error)
        }), 500


# Serve generated images
@app.route("/generated/<path:filename>")
def generated_file(filename):
    return send_from_directory(OUTPUT_DIR, filename)


# Start application
if __name__ == "__main__":
    print("=" * 45)
    print("FASHION SKETCH AI")
    print("Python:", sys.executable)
    print("PyTorch available:", importlib.util.find_spec("torch") is not None)
    print("Project folder:", BASE_DIR)
    print("=" * 45)

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )
