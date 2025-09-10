


import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def email_sent(email_to):
    fromaddr = "radwanhossen1511011m@gmail.com"
    toadd= email_to
    msg=MIMEMultipart()

    msg['From'] = fromaddr
    msg['To'] = toadd
    msg['subject'] = "Blood Donation"

    body="""
    <p>I need a bag of blood. Please help...</p>
    """
    msg.attach(MIMEText(body,'html'))


    server= smtplib.SMTP('smtp.gmail.com',587)
    server.starttls()

    server.login(fromaddr,"N@U#S$U5751070   ")
    text = msg.as_string()
    server.sendmail(fromaddr, toadd, text)
    server.quit()
