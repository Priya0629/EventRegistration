from flask import Flask, render_template, request
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

EMAIL_ADDRESS = 'kammitilakshmipriya@gmail.com'  # Replace with your email
EMAIL_PASSWORD = 'ppmp nrdf mzyx anjx'        # Use app password if Gmail

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    name = request.form['name']
    email = request.form['email']
    event = request.form['event']

    send_confirmation_email(name, email, event)

    return f'<h2>Thank you, {name}! A confirmation email has been sent to {email}.</h2>'

def send_confirmation_email(name, to_email, event):
    msg = EmailMessage()
    msg['Subject'] = 'College Fest 2025 - Event Registration Confirmation'
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = to_email

    msg.set_content(f'''
    Hi {name},

    Thank you for registering for the {event} event at College Fest 2025.

    Date: August 10, 2025
    Venue: College Auditorium

    We look forward to seeing you!

    Regards,
    College Fest Team
    ''')

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        smtp.send_message(msg)

if __name__ == '__main__':
    app.run(debug=True)