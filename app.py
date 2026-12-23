"""Label service of a small warehouse."""
from flask import Flask, request

app = Flask(__name__)


@app.route("/label")
def label():
    return {"text": request.args.get("text", "")[:80]}
