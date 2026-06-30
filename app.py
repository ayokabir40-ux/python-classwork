"""
app.py — QR-Code Based Verification System for Vehicle and Driver Documentation
Final Year Project Prototype

Run:
    python app.py
Then visit http://<your-laptop-ip>:5000 from your phone on the same Wi-Fi.
"""
import os
import uuid
import socket
from datetime import date, datetime

import qrcode
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from itsdangerous import URLSafeSerializer, BadSignature

from db import query

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "Ayokabir1*&")

# Separate, salted serializer just for QR tokens. Using a distinct salt from
# Flask's session cookie keeps the two signing contexts independent, so a
# leaked QR token can't be used to forge a session cookie or vice versa.
qr_serializer = URLSafeSerializer(app.secret_key, salt="qr-verification-token")

QR_FOLDER = os.path.join(app.root_path, "static", "qrcodes")
os.makedirs(QR_FOLDER, exist_ok=True)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def login_required(view):
    from functools import wraps

    @wraps(view)
    def wrapped(*args, **kwargs):
        if "officer_id" not in session:
            return redirect(url_for("login", next=request.path))
        return view(*args, **kwargs)
    return wrapped


def doc_status(expiry_date):
    """Return 'Valid' or 'Expired' based on an expiry date."""
    if not expiry_date:
        return "Unknown"
    if isinstance(expiry_date, str):
        expiry_date = datetime.strptime(expiry_date, "%Y-%m-%d").date()
    return "Valid" if expiry_date >= date.today() else "Expired"


def get_local_ip():
    """Best-effort detection of the LAN IP so the QR/URL works from a phone."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip


def generate_qr_for_driver(reference_id):
    """Generate and save a QR code that encodes a SIGNED verification token,
    not the raw reference_id. This is the anti-cloning measure: the token can
    only be produced by someone holding the app's secret key, so a forged or
    hand-edited URL (e.g. someone guessing/incrementing another driver's
    reference_id) will fail signature verification instead of returning data.
    """
    base_url = os.environ.get("PUBLIC_BASE_URL")
    if not base_url:
        base_url = f"http://{get_local_ip()}:5000"

    token = qr_serializer.dumps(reference_id)
    verify_url = f"{base_url}/verify/{token}"

    img = qrcode.make(verify_url)
    filepath = os.path.join(QR_FOLDER, f"{reference_id}.png")
    img.save(filepath)
    return f"qrcodes/{reference_id}.png", verify_url


def resolve_token(token):
    """Validate a signed QR token and return the underlying reference_id,
    or None if the token is invalid/tampered with."""
    try:
        return qr_serializer.loads(token)
    except BadSignature:
        return None


# ---------------------------------------------------------------------------
# Auth (Officer / Admin side)
# ---------------------------------------------------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        officer = query("SELECT * FROM officers WHERE username = %s", (username,), fetchone=True)
        if officer and check_password_hash(officer["password_hash"], password):
            session["officer_id"] = officer["id"]
            session["officer_name"] = officer["full_name"]
            flash(f"Welcome back, {officer['full_name']}.", "success")
            return redirect(request.args.get("next") or url_for("dashboard"))
        flash("Fraudster, recheck what you typed")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("login"))


# ---------------------------------------------------------------------------
# Officer / Admin dashboard
# ---------------------------------------------------------------------------

@app.route("/")
@login_required
def dashboard():
    drivers = query(
        "SELECT id, reference_id, full_name, phone_number, date_registered "
        "FROM drivers ORDER BY date_registered DESC",
        fetchall=True,
    )
    total = len(drivers) if drivers else 0
    return render_template("dashboard.html", drivers=drivers, total=total)


@app.route("/register", methods=["GET", "POST"])
@login_required
def register_driver():
    if request.method == "POST":
        f = request.form

        reference_id = str(uuid.uuid4())

        driver_id = query(
            "INSERT INTO drivers (reference_id, full_name, phone_number, address, registered_by) "
            "VALUES (%s, %s, %s, %s, %s)",
            (reference_id, f["full_name"], f.get("phone_number"), f.get("address"), session["officer_id"]),
            commit=True,
        )

        query(
            "INSERT INTO driver_license (driver_id, license_number, license_class, date_issued, date_expiry) "
            "VALUES (%s, %s, %s, %s, %s)",
            (driver_id, f["license_number"], f.get("license_class"), f.get("license_issued") or None, f.get("license_expiry") or None),
            commit=True,
        )

        query(
            "INSERT INTO vehicle_particulars "
            "(driver_id, plate_number, vehicle_make, vehicle_model, vehicle_color, chassis_number, date_issued, date_expiry) "
            "VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
            (driver_id, f["plate_number"], f.get("vehicle_make"), f.get("vehicle_model"),
             f.get("vehicle_color"), f.get("chassis_number"), f.get("vehicle_issued") or None, f.get("vehicle_expiry") or None),
            commit=True,
        )

        query(
            "INSERT INTO road_worthiness (driver_id, certificate_number, date_issued, date_expiry, inspection_center) "
            "VALUES (%s, %s, %s, %s, %s)",
            (driver_id, f["rw_certificate_number"], f.get("rw_issued") or None, f.get("rw_expiry") or None, f.get("rw_center")),
            commit=True,
        )

        query(
            "INSERT INTO insurance (driver_id, policy_number, provider_name, policy_type, date_issued, date_expiry) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (driver_id, f["policy_number"], f.get("provider_name"), f.get("policy_type"),
             f.get("insurance_issued") or None, f.get("insurance_expiry") or None),
            commit=True,
        )

        qr_path, verify_url = generate_qr_for_driver(reference_id)
        query("UPDATE drivers SET photo_path = %s WHERE id = %s", (qr_path, driver_id), commit=True)

        flash("Driver profile registered and QR code generated.", "success")
        return redirect(url_for("driver_profile", driver_id=driver_id))

    return render_template("register.html")


@app.route("/driver/<int:driver_id>")
@login_required
def driver_profile(driver_id):
    driver = query("SELECT * FROM drivers WHERE id = %s", (driver_id,), fetchone=True)
    if not driver:
        flash("Driver not found.", "error")
        return redirect(url_for("dashboard"))

    license_ = query("SELECT * FROM driver_license WHERE driver_id = %s", (driver_id,), fetchone=True)
    vehicle = query("SELECT * FROM vehicle_particulars WHERE driver_id = %s", (driver_id,), fetchone=True)
    rw = query("SELECT * FROM road_worthiness WHERE driver_id = %s", (driver_id,), fetchone=True)
    insurance = query("SELECT * FROM insurance WHERE driver_id = %s", (driver_id,), fetchone=True)

    return render_template(
        "driver_profile.html",
        driver=driver, license=license_, vehicle=vehicle, rw=rw, insurance=insurance,
        doc_status=doc_status,
        verify_token=qr_serializer.dumps(driver["reference_id"]),
    )


# ---------------------------------------------------------------------------
# Scan page (officer scans a QR code with phone/laptop camera)
# ---------------------------------------------------------------------------

@app.route("/scan")
@login_required
def scan():
    return render_template("scan.html")


# ---------------------------------------------------------------------------
# Verification endpoint — this is what the QR code links to.
# A handheld scanner / POS-style device would hit this same URL/endpoint;
# the officer's camera (web) is used here to simulate that hardware.
# ---------------------------------------------------------------------------

@app.route("/verify/<token>")
def verify(token):
    reference_id = resolve_token(token)
    if reference_id is None:
        return render_template("verify_result.html", found=False, invalid_token=True)

    driver = query("SELECT * FROM drivers WHERE reference_id = %s", (reference_id,), fetchone=True)
    if not driver:
        return render_template("verify_result.html", found=False)

    license_ = query("SELECT * FROM driver_license WHERE driver_id = %s", (driver["id"],), fetchone=True)
    vehicle = query("SELECT * FROM vehicle_particulars WHERE driver_id = %s", (driver["id"],), fetchone=True)
    rw = query("SELECT * FROM road_worthiness WHERE driver_id = %s", (driver["id"],), fetchone=True)
    insurance = query("SELECT * FROM insurance WHERE driver_id = %s", (driver["id"],), fetchone=True)

    if "officer_id" in session:
        query(
            "INSERT INTO scan_log (driver_id, scanned_by) VALUES (%s, %s)",
            (driver["id"], session["officer_id"]),
            commit=True,
        )

    return render_template(
        "verify_result.html",
        found=True, driver=driver, license=license_, vehicle=vehicle, rw=rw, insurance=insurance,
        doc_status=doc_status,
    )


@app.route("/api/verify/<token>")
def api_verify(token):
    """JSON endpoint — this is the integration point a real POS/handheld
    scanner device would call after reading the QR code, instead of
    rendering an HTML page."""
    reference_id = resolve_token(token)
    if reference_id is None:
        return jsonify({"found": False, "error": "invalid_or_tampered_token"}), 400

    driver = query("SELECT * FROM drivers WHERE reference_id = %s", (reference_id,), fetchone=True)
    if not driver:
        return jsonify({"found": False}), 404

    license_ = query("SELECT * FROM driver_license WHERE driver_id = %s", (driver["id"],), fetchone=True)
    vehicle = query("SELECT * FROM vehicle_particulars WHERE driver_id = %s", (driver["id"],), fetchone=True)
    rw = query("SELECT * FROM road_worthiness WHERE driver_id = %s", (driver["id"],), fetchone=True)
    insurance = query("SELECT * FROM insurance WHERE driver_id = %s", (driver["id"],), fetchone=True)

    def serialize(row):
        if not row:
            return None
        return {k: (v.isoformat() if isinstance(v, (date, datetime)) else v) for k, v in row.items()}

    return jsonify({
        "found": True,
        "driver": serialize(driver),
        "license": serialize(license_),
        "license_status": doc_status(license_["date_expiry"]) if license_ else None,
        "vehicle_particulars": serialize(vehicle),
        "vehicle_status": doc_status(vehicle["date_expiry"]) if vehicle else None,
        "road_worthiness": serialize(rw),
        "road_worthiness_status": doc_status(rw["date_expiry"]) if rw else None,
        "insurance": serialize(insurance),
        "insurance_status": doc_status(insurance["date_expiry"]) if insurance else None,
    })


if __name__ == "__main__":
    print("\n  Local IP for phone access:", get_local_ip())
    print("  Open this on your laptop:   http://127.0.0.1:5000")
    print("  Open this on your phone:    http://%s:5000\n" % get_local_ip())
    app.run(host="0.0.0.0", port=5000, debug=True)
