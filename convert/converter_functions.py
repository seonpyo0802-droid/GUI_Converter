def mm(input_value, units):
    if units == 'in':
        output_value = input_value * 0.0393701
        return output_value
    elif units == 'ft':
        output_value = input_value * 0.00328084
        return output_value
    elif units == 'yrd':
        output_value = input_value * 0.00109361
        return output_value
    elif units == 'mile':
        output_value = input_value * 6.2137e-6
        return output_value
    else:
        output_value = "Error"
        return output_value

def cm(input_value, units):
    if units == 'in':
        output_value = input_value * 0.393701
        return output_value
    elif units == 'ft':
        output_value = input_value * 0.0328084
        return output_value
    elif units == 'yrd':
        output_value = input_value * 0.0109361
        return output_value
    elif units == 'mile':
        output_value = input_value * 6.2137e-5
        return output_value
    else:
        output_value = "Error"
        return output_value

def m(input_value, units):
    if units == 'in':
        output_value = input_value * 39.3701
        return output_value
    elif units == 'ft':
        output_value = input_value * 3.28084
        return output_value
    elif units == 'yrd':
        output_value = input_value * 1.09361
        return output_value
    elif units == 'mile':
        output_value = input_value * 0.000621371
        return output_value
    else:
        output_value = "Error"
        return output_value

def km(input_value, units):
    if units == 'in':
        output_value = input_value * 39370.1
        return output_value
    elif units == 'ft':
        output_value = input_value * 3280.84
        return output_value
    elif units == 'yrd':
        output_value = input_value * 1093.61
        return output_value
    elif units == 'mile':
        output_value = input_value * 0.621371
        return output_value
    else:
        output_value = "Error"
        return output_value

def mg(input_value,units):
    if units=='lb':
        output_value = input_value*2.2046e-6
        return output_value
    elif units=='ton':
        output_value = input_value*2.2046e-6/2000
        return output_value

def g(input_value,units):
    if units=='lb':
        output_value = input_value*2.2046e-6*100
        return output_value
    elif units=='ton':
        output_value = input_value*2.2046e-6/2000*100
        return output_value

def kg(input_value,units):
    if units=='lb':
        output_value = input_value*2.2046e-6*100000
        return output_value
    elif units=='ton':
        output_value = input_value*2.2046e-6/2000*100000
        return output_value

def tonne(input_value,units):
    if units=='lb':
        output_value = input_value*2.2046e-6*100000000
        return output_value
    elif units=='ton':
        output_value = input_value*2.2046e-6/2000*10000000
        return output_value