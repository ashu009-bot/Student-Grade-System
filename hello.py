class doasge_calculator:
    def information(self):
        self.name = input("enter the name ::--")

        try:  
            self.age = int(input("enter the age ::--"))
            self.weight = int(input("enter the weight ::--"))
            self.adultdose = int(input("enter the adultdose ::-=-"))
            self.dose_calculation()
        except ValueError:
            print("Error! , sorry! please enter the age , weight ,adultdose in integer value" )
            self.information()
    
    def dose_calculation(self):
        if self.age >= 18:
            print(f"the patient {self.name} is an adult give adultdose of {self.adultdose} mg ")
            self.save_the_file(0,0)
        else:
            print("the patient is not an adult ! we have to calculate the dose ...")
            print(" ")
            print("Calculating the doses")
            self.save_the_file(self.adultdose,dosage_A,dosage_B)

            dosage_A = (self.age / (self.age + 12)) * self.adultdose
            dosage_B =  (self.weight / 70) * self.adultdose

            print(f"the dose According to young's formula is {dosage_A:.2f} mg ")    
            print(f"the dose According to clarks formula is {dosage_B:.2f} mg ")
    def save_the_file(self, young ,clark):
        with open("ashuojha.txt", "w") as file:
            file.write(f"patient :{self.name} | age : {self.age} | adultdose : {self.adultdose} mg | young's : {young:.2f} mg | clark's : {clark:.2f} mg \n")


print(" PHARMA DOASAGE CALCULATOR ")
app = doasge_calculator()
while True:
    app.information()

    repeat = input("Enter yes or no if you wants to check the dosage for another patient").lower()
    if repeat != "yes":
        print("thanks for using the dosage calculator!    good bye !")
        break    





               
