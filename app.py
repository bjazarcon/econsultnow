from flask import Flask, render_template_string, request, redirect, url_for, flash


app = Flask(__name__)
app.secret_key = "change-this-secret-key"


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
  <title>Online Check-Ups Appointment</title>
  <style>
    /* ===== GENERAL STYLING ===== */
    body {
      margin: 0;
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      background: linear-gradient(rgba(0,124,137,0.8), rgba(0,124,137,0.8)),
        url('https://images.unsplash.com/photo-1588776814546-61a5f5e0a52b') no-repeat center center/cover;
      color: #333;
    }
    header {
      text-align: center;
      padding: 40px 20px;
      color: white;
    }
    header h1 {
      font-size: 2.8em;
      margin-bottom: 10px;
    }
    header p {
      font-size: 1.2em;
      opacity: 0.9;
    }

    /* ===== FORM CONTAINER ===== */
    .container {
      max-width: 600px;
      margin: 40px auto;
      background: white;
      padding: 30px;
      border-radius: 16px;
      box-shadow: 0 6px 20px rgba(0,0,0,0.2);
      animation: fadeIn 1.2s ease;
    }
    .container h2 {
      text-align: center;
      color: #007c89;
      margin-bottom: 20px;
    }

    /* ===== FORM FIELDS ===== */
    label {
      font-weight: bold;
      margin: 12px 0 6px;
      display: block;
    }
    input, select, textarea {
      width: 100%;
      padding: 12px;
      border: 1px solid #ccc;
      border-radius: 8px;
      font-size: 16px;
      margin-bottom: 15px;
      transition: border 0.3s ease;
    }
    input:focus, select:focus, textarea:focus {
      border-color: #007c89;
      outline: none;
    }

    /* ===== BUTTON ===== */
    button {
      width: 100%;
      padding: 14px;
      background: #007c89;
      color: white;
      font-size: 18px;
      border: none;
      border-radius: 10px;
      cursor: pointer;
      transition: background 0.3s ease;
    }
    button:hover {
      background: #005f66;
    }

    /* ===== CONFIRMATION ===== */
    .success {
      background: #d1f7d1;
      color: #2d6a2d;
      padding: 15px;
      border-radius: 10px;
      margin-top: 20px;
      text-align: center;
      display: none;
      font-weight: bold;
    }

    .success.visible {
      display: block;
    }

    /* ===== ANIMATION ===== */
    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(30px); }
      to { opacity: 1; transform: translateY(0); }
    }
  </style>
</head>
<body>

  <header>
    <h1>Online Check-Ups Appointment</h1>
    <p>Book your health check-up easily and conveniently online</p>
  </header>

  <div class=\"container\">
    <h2>Book an Appointment</h2>
    <form id=\"appointmentForm\" method=\"POST\" action=\"\">
      <label for=\"name\">Full Name*</label>
      <input type=\"text\" id=\"name\" name=\"name\" required value=\"{{ request.form.get('name','') }}\">

      <label for=\"email\">Email*</label>
      <input type=\"email\" id=\"email\" name=\"email\" required value=\"{{ request.form.get('email','') }}\">

      <label for=\"doctor\">Choose Doctor*</label>
      <select id=\"doctor\" name=\"doctor\" required>
        <option value=\"\">-- Select Doctor --</option>
        {% set doctors = [
          'Dr. Sarah Johnson - General Physician',
          'Dr. Michael Smith - Cardiologist',
          'Dr. Anna Lee - Pediatrician',
          'Dr. John Doe - Dermatologist'
        ] %}
        {% for d in doctors %}
          <option value=\"{{ d }}\" {% if request.form.get('doctor') == d %}selected{% endif %}>{{ d }}</option>
        {% endfor %}
      </select>

      <label for=\"date\">Select Date*</label>
      <input type=\"date\" id=\"date\" name=\"date\" required value=\"{{ request.form.get('date','') }}\">

      <label for=\"time\">Select Time*</label>
      <input type=\"time\" id=\"time\" name=\"time\" required value=\"{{ request.form.get('time','') }}\">

      <label for=\"notes\">Additional Notes</label>
      <textarea id=\"notes\" name=\"notes\" rows=\"3\" placeholder=\"Enter any concerns...\">{{ request.form.get('notes','') }}</textarea>

      <button type=\"submit\">Book Appointment</button>
    </form>

    {% with messages = get_flashed_messages() %}
      {% if messages %}
        <div class=\"success visible\">
          ✅ {{ messages[0] }}
        </div>
      {% endif %}
    {% endwith %}
  </div>

  <script>
    // Keep the client-side simple validation for better UX
    document.getElementById("appointmentForm").addEventListener("submit", function(event) {
      const name = document.getElementById("name").value.trim();
      const email = document.getElementById("email").value.trim();
      const doctor = document.getElementById("doctor").value;
      const date = document.getElementById("date").value;
      const time = document.getElementById("time").value;

      if (!name || !email || !doctor || !date || !time) {
        event.preventDefault();
        alert("⚠️ Please fill in all required fields.");
      }
    });
  </script>

</body>
</html>
"""


def is_valid_email(email: str) -> bool:
    return "@" in email and "." in email.rsplit("@", 1)[-1]


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = (request.form.get("name") or "").strip()
        email = (request.form.get("email") or "").strip()
        doctor = (request.form.get("doctor") or "").strip()
        date = (request.form.get("date") or "").strip()
        time = (request.form.get("time") or "").strip()

        missing_fields = [
            label for key, label in [
                ("name", "Full Name"),
                ("email", "Email"),
                ("doctor", "Doctor"),
                ("date", "Date"),
                ("time", "Time"),
            ] if not (request.form.get(key) or "").strip()
        ]

        if missing_fields:
            flash(f"Please fill in all required fields: {', '.join(missing_fields)}.")
            return render_template_string(HTML_TEMPLATE)

        if not is_valid_email(email):
            flash("Please enter a valid email address.")
            return render_template_string(HTML_TEMPLATE)

        flash("Appointment successfully booked! We’ll contact you via email.")
        return redirect(url_for("index"))

    return render_template_string(HTML_TEMPLATE)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)


