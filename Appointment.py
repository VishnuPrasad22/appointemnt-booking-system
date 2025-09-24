doctors = [

    {"name" : "Dr. Deepak Charles",	"specialization" :"Haematology & Haemato-Oncology"} ,

    {"name" : "Dr. Sajan Koshy", "specialization" :"Paediatric Cardiac Surgery"},

    {"name" : "Dr. Anup P Nair" , "specialization" :"Neuro-spine Surgery"},

    {"name" : "Dr. Arun R Warrier",	"specialization" :"Medical Oncology"},

    {"name" : "Dr. Durgapoorna" ,"specialization" :"Radiation Oncology"}
        
]

# print("APPOINTMENT BOOKING SYSTEM\n")
# print("WELCOME TO ASTER MEDICITY\n")


appointments = []



def available_doctors():
    print("Available doctors are :......\n")
    count = 1

    for i in doctors:
       print(f"{count}. {i['name']}")
       print(f"Specialization :{i['specialization']}")
       print()
       count += 1
       



def book_appointment():

   available_doctors()

   option = True

   while option == True:

      choice = int(input("select the doctor by number :"))
      
      if choice < 1 or choice > len(doctors):
         
         print("Sorry Invalid One...")

      else:
         
         doctor = doctors[choice - 1]

         name = input("enter the patient name :\n")

         age = int(input("enter the patient age :\n"))

         while True:
            
            slot = int(input("Enter the time b/w 9 AM - 1 PM :\n"))

            if slot < 9 or slot > 13 :
               
               print("Enter the correct time !!")
               continue

            slot_taken = False
            
            for i in appointments:
               if i["doctor"] == doctor["name"] and i["slot"] == slot:
                  print(f"Sorry, {doctor['name']} is already booked at {slot}:00!")
                  slot_taken = True
                  break

            if  slot_taken:
               continue
         
            appointment = {
               "doctor": doctor["name"],
               "Specialization": doctor["specialization"],
               "Patient Name": name,
               "age": age,
               "slot": slot
                }
            appointments.append(appointment)
            print(f"Your Appointment has been booked on {slot}:00")
            break
      
      user_choice = input("Do you want to book any other Patients :")

      if user_choice == "no":

         print("Thank You...")
         
         option = False
   
    



def view_appointments():
   if not appointments:
      print("No appointments booked yet!")
   else:

      for i in appointments:
         print(f"Patient name: {i['Patient Name']} Age: {i['age']}  "
         f"Doctor: {i['doctor']} Specialization: {i['Specialization']} "
         f"slot: {i['slot']}")


def cancel_appointment():

   name1 = input("Enter the Patient name to cancel :")

   for i in appointments:

      if i["Patient Name"] == name1:
         appointments.remove(i)
         print("Appointment Canceled Succesfully...")
         break

         
   else:
         print("Sorry..No appoinments for the patient")

# option = True

# while option == True:

print("WELCOME TO ASTER MEDICITY !\n")
print("1. To view doctors :")
print("2. To Book Appointment :")
print("3. To view the booked Appointment :")
print("4. To Cancel the booked Appointment")
print("5. Exit")

try:
    user_menu = int(input("enter the option :"))

except ValueError:
       print("Enter a proper option. ")
    
if user_menu == 1:
        available_doctors()

elif user_menu == 2:
        book_appointment()

elif user_menu == 3:
        view_appointments()

elif user_menu == 4:
        cancel_appointment()

elif user_menu == 5:
        print("Thankyou for using...")
        
        
else:
       print("Invalid choice ...")

    




    

   
# book_appointment()
# view_appoinments()
# cancel_appointment()


