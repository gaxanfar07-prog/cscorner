registered_email="gaxanfar07@gmail.com"
registered_password="12345"
r_otp=4522

email=input('enter your registered_email: ')

if email==registered_email:
   password=input('enter your password')

   if password=='registered_password':
      print("enter otp")

      if r_otp==r_otp:
         print('login scussfully')
      else: 
        print('wrong otp')

   else:
    print('wrong password')

else:
   print('wrong email')




