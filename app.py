from flask import Flask, render_template, request, send_file
import pdfkit
import os
import uuid
import qrcode

app = Flask(__name__)

# wkhtmltopdf path
config = pdfkit.configuration(
    wkhtmltopdf=r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
)


# HOME PAGE
@app.route('/')
def home():
    return render_template("index.html")


# PREVIEW CERTIFICATE
@app.route('/preview')
def preview():

    name = request.args.get("name")

    return render_template(
        "certificate.html",
        name=name,
        cert_id="PREVIEW",
        logo_path=os.path.abspath("static/logo.png"),
        qr_path=os.path.abspath("static/sampleqr.png"),
        founder_sign=os.path.abspath("static/founder.png"),
        cofounder_sign=os.path.abspath("static/cofounder.png")
    )


# DOWNLOAD CERTIFICATE
@app.route('/download')
def download():

    name = request.args.get("name")

    cert_id = str(uuid.uuid4())

    # TEXT INSIDE QR
    qr_text = f"""
CONNECT Web Development Workshop Certificate

Name: {name}
Certificate ID: {cert_id}
Workshop: Build Your First Website in 3 Hours
Issued On: 15 March 2026
Organization: CONNECT
"""

    # generate QR
    qr = qrcode.make(qr_text)

    qr_path = f"static/qr_{cert_id}.png"
    qr.save(qr_path)

    rendered = render_template(
        "certificate.html",
        name=name,
        cert_id=cert_id,
        logo_path=os.path.abspath("static/logo.png"),
        qr_path=os.path.abspath(qr_path),
        founder_sign=os.path.abspath("static/founder.png"),
        cofounder_sign=os.path.abspath("static/cofounder.png")
    )

    pdf_file = f"{name}_CONNECT_certificate.pdf"

    options = {
        'enable-local-file-access': None,
        'orientation': 'Landscape',
        'page-size': 'A4',
        'margin-top': '0mm',
        'margin-bottom': '0mm',
        'margin-left': '0mm',
        'margin-right': '0mm'
    }

    pdfkit.from_string(rendered, pdf_file, configuration=config, options=options)

    return send_file(pdf_file, as_attachment=True)

# VERIFY PAGE (optional)
@app.route('/verify/<cert_id>')
def verify(cert_id):

    name = request.args.get("name")

    return render_template(
        "certificate.html",
        name=name,
        cert_id=cert_id,
        logo_path=os.path.abspath("static/logo.png"),
        qr_path=os.path.abspath("static/sampleqr.png"),
        founder_sign=os.path.abspath("static/founder.png"),
        cofounder_sign=os.path.abspath("static/cofounder.png")
    )


if __name__ == "__main__":
    app.run(debug=True)