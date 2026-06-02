print('======UNIT CONVERTER======')
Temp_celsius=float(input("enter temperature in celsius:"))
Distance_km=float(input("enter distance in km:"))
Currency_rupees=float(input("enter currency in rupees:"))

Fahrenheit=(9/5)*Temp_celsius+32     #Temperature conversion

Miles=Distance_km*0.621              #Distance conversion

Dollars=Currency_rupees/86            #Currency conversion

print('Temperature in Fahrenheit',round(Fahrenheit,2))

print('Distance in Miles',round(Miles,2))

print('Currency in Dollars',round(Dollars,2))

print("Thank you for using UNIT CONVERTER!")

