import PySimpleGUI as sg
import converter_functions as cf

sg.theme("DarkBrown1")

converter_layout=[
    [sg.Text("Converter Tool",font=('Ariel',60),justification='center')],
    [sg.Text('Distance',font=('Ariel',20))],
    [sg.Input("Enter the Value",key='-INPUTD-',expand_y=True,size=(20,1),font=('Ariel',20)),
    sg.Combo(['mm','cm','m','km'],default_value='mm',size=(10,1),font=('Ariel',20),key='-UNITS1-',readonly=True)],
    [sg.Input("??????",key='-RESULTD-',expand_y=True,size=(20,1),font=('Ariel',20),readonly=True),
    sg.Combo(['in','ft','yrd','mile'],default_value='in',size=(10,1),font=('Ariel',20),key='-UNITS2-',readonly=True)],
    [sg.Button('Convert',key="-CONVERTD-",size=(7,1),font=('Ariel',20))],
    [sg.HorizontalSeparator()],[sg.Text("Converter Tool",font=('Ariel',60),justification='center')],
    [sg.Text('Weight',font=('Ariel',20))],
    [sg.Input("Enter the Value",key='-INPUTW-',expand_y=True,size=(20,1),font=('Ariel',20)),
    sg.Combo(['mg','g','kg','tonne'],default_value='mg',size=(10,1),font=('Ariel',20),key='-UNITS3-',readonly=True)],
    [sg.Input("??????",key='-RESULTW-',expand_y=True,size=(20,1),font=('Ariel',20),readonly=True),
    sg.Combo(['lb','ton'],default_value='lb',size=(10,1),font=('Ariel',20),key='-UNITS4-',readonly=True)],
    [sg.Button('Convert',key="-CONVERTW-",size=(7,1),font=('Ariel',20))]
]

converter_window = sg.Window('Default', converter_layout,element_justification='center')

while True:
    event, values = converter_window.read()
    
    if event == sg.WIN_CLOSED:
        break
    if event=='-CONVERTD-':
        units1 = values['-UNITS1-']
        units2 = values['-UNITS2-']
        input_value = values['-INPUTD-']
        if units1 == 'mm':
            try:
                output_value=cf.mm(int(input_value),units2)
                converter_window['-RESULTD-'].update(str(output_value))
            except:
                if input_value.lower()=='steve is dumb':
                    converter_window['-RESULT-'].update('YES')
                elif input_value.lower()=='ryan is dumb':
                    converter_window['-RESULTD-'].update('NO')
                else:
                    converter_window['-RESULTD-'].update('Error')
        elif units1 == 'cm':
            try:
                output_value=cf.cm(int(input_value),units2)
                converter_window['-RESULTD-'].update(str(output_value))
            except:
                if input_value.lower()=='steve is dumb':
                    converter_window['-RESULTD-'].update('YES')
                elif input_value.lower()=='ryan is dumb':
                    converter_window['-RESULTD-'].update('NO')
                else:
                    converter_window['-RESULTD-'].update('Error')
        elif units1 == 'm':
            try:
                output_value=cf.m(int(input_value),units2)
                converter_window['-RESULTD-'].update(str(output_value))
            except:
                if input_value.lower()=='steve is dumb':
                    converter_window['-RESULTD-'].update('YES')
                elif input_value.lower()=='ryan is dumb':
                    converter_window['-RESULTD-'].update('NO')
                else:
                    converter_window['-RESULTD-'].update('Error')
        elif units1 == 'km':
            try:
                output_value=cf.km(int(input_value),units2)
                converter_window['-RESULTD-'].update(str(output_value))
            except:
                if input_value.lower()=='steve is dumb':
                    converter_window['-RESULTD-'].update('YES')
                elif input_value.lower()=='ryan is dumb':
                    converter_window['-RESULTD-'].update('NO')
                else:
                    converter_window['-RESULTD-'].update('Error')
    if event=='-CONVERTW-':
        units1 = values['-UNITS3-']
        units2 = values['-UNITS4-']
        input_value = values['-INPUTW-']
        if units1 == 'mg':
            try:
                output_value=cf.mg(int(input_value),units2)
                converter_window['-RESULTW-'].update(str(output_value))
            except:
                if input_value.lower()=='steve is dumb':
                    converter_window['-RESULT-'].update('YES')
                elif input_value.lower()=='ryan is dumb':
                    converter_window['-RESULTW-'].update('NO')
                else:
                    converter_window['-RESULTW-'].update('Error')
        elif units1 == 'g':
            try:
                output_value=cf.g(int(input_value),units2)
                converter_window['-RESULTW-'].update(str(output_value))
            except:
                if input_value.lower()=='steve is dumb':
                    converter_window['-RESULTW-'].update('YES')
                elif input_value.lower()=='ryan is dumb':
                    converter_window['-RESULTW-'].update('NO')
                else:
                    converter_window['-RESULTW-'].update('Error')
        elif units1 == 'kg':
            try:
                output_value=cf.kg(int(input_value),units2)
                converter_window['-RESULTW-'].update(str(output_value))
            except:
                if input_value.lower()=='steve is dumb':
                    converter_window['-RESULTW-'].update('YES')
                elif input_value.lower()=='ryan is dumb':
                    converter_window['-RESULTW-'].update('NO')
                else:
                    converter_window['-RESULTW-'].update('Error')
        elif units1 == 'tonne':
            try:
                output_value=cf.tonne(int(input_value),units2)
                converter_window['-RESULTW-'].update(str(output_value))
            except:
                if input_value.lower()=='steve is dumb':
                    converter_window['-RESULTW-'].update('YES')
                elif input_value.lower()=='ryan is dumb':
                    converter_window['-RESULTW-'].update('NO')
                else:
                    converter_window['-RESULTW-'].update('Error')
converter_window.close()