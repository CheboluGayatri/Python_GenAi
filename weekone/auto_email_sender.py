import smtplib
sender_email="gayathrichebolu6@gmail.com" 
receiver_email="gayathrichebolu2005@gmail.com"
message="hello how are you" 
#gmail server 
#setup the gamil server 
server=smtplib.SMTP("smtp.gmail.com",587) 
#server connection 
server.starttls() #transport layer security  
#enter login to email account 
server.login(sender_email,"siyd fefb luge ukhk") 
#send the mail 
server.sendmail(sender_email,receiver_email,message)
server.quit() 
print("mail done") 