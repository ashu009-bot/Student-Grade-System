class dosage_calculator:
    def information(self):
        self.name = input("Enter the name of the patient::---")
        try:
             self.age = int(input("Enter the age of the patient::"))
             self.weight = int(input("Enter the weight of the patient in Kg::--"))
             self.adultdose = int(input("Enter the adult dose in mg::--"))
             self.dose_calulation() 
        except ValueError:
            print("Error! Try to type numbers for weight, age, and adult dose.")  
            self.information() 

    def dose_calulation(self):
        if self.age >= 18:
            print(f"The patient {self.name} is an adult! Give adult dose of {self.adultdose} mg")
            # We only pass the child doses (0 and 0) as 'carried' info
            self.save_the_file(0, 0)
        else:
            print(f"The patient {self.name} is not an adult! Calculating doses...") 
            
            dosage_A = (self.age / (self.age + 12)) * self.adultdose
            dosage_B = (self.weight / 70) * self.adultdose

            # Pass the calculation results to the saving method
            self.save_the_file(dosage_A, dosage_B)

            print(f"The dose according to Young's rule is {dosage_A:.2f} mg")
            print(f"The dose according to Clark's rule is {dosage_B:.2f} mg")

    def save_the_file(self, young, clark):
        # We use 'a' to append so we don't delete old data
        with open("pharma_dose_calculator.txt", "a") as file:
            # We use self.adultdose directly from the class memory
            file.write(f"Patient: {self.name} | Age: {self.age} | Adult Dose: {self.adultdose}mg | Young's: {young:.2f}mg | Clark's: {clark:.2f}mg\n")
            print("---- Record saved to pharma_dose_calculator.txt ----")

# --- EXECUTION ---
app = dosage_calculator()
while True:
    app.information()
    repeat = input("\nType 'yes' for another patient, or 'no' to exit: ").lower()
    if repeat != "yes":
        print("Thank you for using dosage calculator! Good bye!")
        break