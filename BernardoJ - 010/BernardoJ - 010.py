"""
TEMPERATURE CONVERTER

Temperature conversion between Fahrenheit and Celsius.
Illustrates the use of numeric data fields.
"""

from breezypythongui import EasyFrame

class TemperatureConverter(EasyFrame):

    def __init__(self):

        EasyFrame.__init__(self, title="Temperature Converter")

        # Labels
        self.addLabel(text="Fahrenheit", row=0, column=0)
        self.addLabel(text="Celsius", row=0, column=1)

        # Numeric Entry Fields
        self.fahrField = self.addFloatField(value=32.0, row=1, column=0, precision=1)
        self.celsiusField = self.addFloatField(value=0.0, row=1, column=1, precision=1)

        # Buttons
        self.addButton(text=">>>>", row=2, column=0, command=self.computeCelsius)
        self.addButton(text="<<<<", row=2, column=1, command=self.computeFahr)

    def computeFahr(self):
        
        celsius = self.celsiusField.getNumber()
        fahrenheit = (celsius * 9 / 5) + 32
        self.fahrField.setNumber(fahrenheit)

    def computeCelsius(self):
    
        fahrenheit = self.fahrField.getNumber()
        celsius = (fahrenheit - 32) * 5 / 9
        self.celsiusField.setNumber(celsius)


def main():

    TemperatureConverter().mainloop()

if __name__ == "__main__":
    main()
