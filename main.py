# BioSignal Lab
# First Python program
def analyse_heart_rate(heart_rate):
    print("Your Heart Rate is :", heart_rate, "BPM")
    if heart_rate < 60:
        print("Heart rate is below 60 BPM")
    elif heart_rate <= 100:
        print("Heart rate is within the typical resting adult range")
    else:
        print("Heart rate is above 100 BPM")
def display_message():
    print("Thank you for using biosignal lab!")
print("Welcome to BioSignal Lab!")
heart_rate = int(input("Enter heart rate(BPM)"))
analyse_heart_rate(heart_rate)
display_message()