from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime, date, timedelta
from storage import load_data, save_data
from models import LabKit

app = Flask(__name__)

kits, protocols = load_data()


# ---------- helpers ----------
def get_kits(protocol):
    return [k for k in kits if k.protocol == protocol]


# ---------- routes ----------
@app.route("/")
def index():
    return render_template("index.html", protocols=protocols)


@app.route("/protocol/<name>")
def protocol_view(name):
    q = request.args.get("q", "").lower()
    today = date.today()
    soon = today + timedelta(days=30)

    filtered = get_kits(name)

    if q:
        filtered = [
            k for k in filtered
            if q in k.kit_type.lower()
            or q in k.accession.lower()
            or q in k.expiry
        ]

    stats = {
        "total": len(filtered),
        "expired": sum(1 for k in filtered if k.expiry < str(today)),
        "soon": sum(1 for k in filtered if str(today) <= k.expiry <= str(soon))
    }

    return render_template(
        "protocol.html",
        protocol=name,
        kits=filtered,
        protocols=protocols,
        stats=stats
    )


@app.route("/add_protocol", methods=["POST"])
def add_protocol():
    name = request.form["protocol"]
    kit_types = request.form["kit_types"].split(",")

    protocols[name] = [k.strip() for k in kit_types if k.strip()]
    save_data(kits, protocols)

    return redirect(url_for("index"))


@app.route("/add_kit/<protocol>", methods=["POST"])
def add_kit(protocol):
    kit_type = request.form["kit_type"]
    expiry = request.form["expiry"]
    accession = request.form["accession"]

    kit = LabKit(protocol, kit_type, expiry, accession)
    kits.append(kit)

    save_data(kits, protocols)
    return redirect(url_for("protocol_view", name=protocol))


@app.route("/delete/<kit_id>/<protocol>")
def delete_kit(kit_id, protocol):
    global kits
    kits = [k for k in kits if k.id != kit_id]

    save_data(kits, protocols)
    return redirect(url_for("protocol_view", name=protocol))


if __name__ == "__main__":
    app.run(debug=True)