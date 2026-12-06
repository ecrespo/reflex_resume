---
paginate: true
footer: Python on Android · FLISOL 2011 Barquisimeto · Ernesto Crespo
---

<!-- _class: lead -->

# Python on Android

---

## Python on Android

- Ernesto Crespo
- Email: ecrespo@gmail.com
- Blog:ernesto-ecrespo.blogspot.com
- FLISOL 2011-Barquisimeto
- twitter: @ernestocrespo

---

## License

- This document is licensed under the GNU Free Documentation License (GFDL). www.gnu.org
- Permission is granted to copy and distribute it by any medium, provided it is done under this same license, the original author is credited, and this notice is included.

---

## Operating System Based on GNU/Linux

- For mobile devices (smartphones
- and tablets)
- Originally developed by Android Inc.
- Acquired by Google in 2005
- Composed of the operating system, libraries,
- middleware, and applications
- Android

---

## Features

- Dalvik Virtual Machine optimized for mobile devices
- Integrated WebKit-based browser
- SQLite database
- OpenGL-based 3D graphics
- Support for audio, video, and images
- Bluetooth, EDGE, 3G, and Wi-Fi
- Camera, GPS, and accelerometer

---

## Components of an Application

- Activities: Basic building blocks that make up an application
- Services: Processes running in the background, no UI
- Broadcast and Intent Receivers: Receive and react to broadcasts, no UI
- Content Providers: Provide data access to other applications

---

## Android Architecture

---

## SL4A Features

- Handle intents
- Launch activities
- Place calls
- Send SMS
- Send emails
- Scan barcodes
- Retrieve location and sensor values
- Use communications such as Wi-Fi or Bluetooth
- Use Text-to-Speech (TTS)
- Retrieve battery information

<!-- Record videos and audio -->

---

## Supported Interpreted Languages

- Shell
- PHP
- JRuby
- Perl
- Python
- Lua
- BeanShell
- Rhino

---

## How Does It Work?

- CPython runs natively
- An API facade exposes a subset of the Android API, accessible via JSON-RPC calls
- This subset is what is available to the interpreter
- The RPC API is compiled into dex bytecode; there is no additional Java interpretation

---

## API

- ActivityResultFacade
- AlarmManagerFacade
- AndroidFacade
- ApplicationManagerFacade
- BatteryManagerFacade
- BluetoothFacade
- CameraFacade
- PulseGeneratorFacade
- SmsFacade
- WifiFacade

<!-- etc -->

---

## API

- The API provided by SL4A is the same across all supported languages.
- API calls return an object with 3 fields:
- id: Numeric value associated with the call.
- result: Value returned by the API, or null if none is returned.
- error: Error description, null if there was no error.

---

## Installing SL4A

- Installation on a mobile phone
- Installation on the Android emulator on Linux: For this case, the Android SDK must be installed

---

## Installing the Python Interpreter

- Tapping the SL4A icon displays a prompt asking to add scripts or interpreters by pressing the menu button, as shown in the following figure.

---

## Installing the Python Interpreter

- Pressing Menu shows several options such as: Add, View, Preferences, Help, Refresh.

---

## Installing the Python Interpreter

- Selecting View opens a menu with several options to display; in this case, we want to view interpreters.

---

## Installing the Python Interpreter

- Tapping Add brings up a list of interpreters; in this case, Python will be installed.

---

## Installing the Python Interpreter

- Selecting Python 2.6.2 starts the installation process for the interpreter and some sample scripts.

---

## Installing the Python Interpreter

- Python now appears alongside Shell in the list of interpreters.

---

## Installing the Python Interpreter

- To test that everything is working, select the interpreter and it will launch.

---

## Installing the Python Interpreter

- Sample Python scripts for working with Android are listed.

---

## Examples: Data Input

- #!/usr/bin/env python
- import android,time
- droid = android.Android()
- texto = droid.dialogGetInput("Escriba su nombre","Nombre:")
- droid.makeToast('Hola %s' %texto[1])
- time.sleep(5)

---

## Examples: Data Input

---

## Examples: Data Input

---

## Examples: Progress Bar

- #!/usr/bin/env python
- import android,time
- droid = android.Android()
- titulo = "Horizontal"
- mensaje = "Este es una barra de progreso horizontal"
- numero = droid.dialogGetInput("Escriba el tiempo","tiempo:")
- droid.dialogCreateHorizontalProgress(titulo,mensaje,int(numero[1]))
- droid.dialogShow()
- for i in range(0,int(numero[1])):
- time.sleep(0.1)

<!-- droid.dialogSetCurrentProgress(i) | droid.dialogDismiss() -->

---

## Examples: Progress Bar

---

## Examples: Progress Bar

---

## Examples: Spinner Bar

- #!/usr/bin/env python
- import android, time
- droid = android.Android()
- title = 'Spinner'
- message = 'Este es un simple progreso spinner.'
- numero = droid.dialogGetInput("Escriba el tiempo","tiempo:")
- droid.dialogCreateSpinnerProgress(title, message)
- droid.dialogShow()
- time.sleep(int(numero[1]))
- droid.dialogDismiss()

---

## Examples: Spinner Bar

---

## Examples: Spinner Bar

---

## Examples: Notification

- #importar módulos android y time
- import android,time
- #Crear la instancia de la clase Android
- droid = android.Android()
- #Se crea el mensaje de notificación.
- droid.notify('Prueba' , 'Hola Mundo!')

---

## Examples: Notification

---

## Examples: Button

- #!/usr/bin/env python
- import android,time
- droid = android.Android()
- title = 'Interfaz de usuario'
- message = 'Esta es una prueba'
- droid.dialogCreateAlert(title, message)
- droid.dialogSetPositiveButtonText('Continuar')
- droid.dialogShow()
- response = droid.dialogGetResponse()
- droid.makeToast('El resultado de la ejecucion del boton es: %s' %response[1]['which'])

<!-- time.sleep(5) -->

---

## Examples: Button

---

## Examples: Button

---

## Examples: Buttons

- #!/usr/bin/env python
- import android
- droid = android.Android()
- title = 'Alerta'
- message = ('Esta alerta tiene 3 botones y' 'se espera que presione uno')
- droid.dialogCreateAlert(title, message)
- droid.dialogSetPositiveButtonText('Si')
- droid.dialogSetNegativeButtonText('No')
- droid.dialogSetNeutralButtonText('Cancelar')
- droid.dialogShow()

<!-- response = droid.dialogGetResponse() | droid.makeToast('El resultado de la ejecucion del boton es: %s' %response[1]['which']) -->

---

## Examples: Buttons

---

## Examples: Buttons

---

## Examples: Buttons

---

## Examples: Buttons

---

## Examples: Single Selection

- #!/usr/bin/env python
- import android,time
- droid = android.Android()
- titulo = 'Color seleccionado'
- droid.dialogCreateAlert(titulo)
- colores = ('amarillo', 'azul', 'rojo')
- droid.dialogSetItems(colores)
- droid.dialogShow()
- respuesta = droid.dialogGetResponse().result
- droid.makeToast('El color seleccionado es: %s' %colores[respuesta['item']])

<!-- time.sleep(5) -->

---

## Examples: Single Selection

---

## Examples: Single Selection

---

## Examples: Single Selection 2

- #!/usr/bin/env python
- import android, time
- droid = android.Android()
- titulo = "Seleccione una ciudad"
- ciudades = ['Valencia','Barquisimeto','Merida','Caracas']
- droid.dialogCreateAlert(titulo)
- droid.dialogSetSingleChoiceItems(ciudades)
- droid.dialogSetPositiveButtonText('Seleccione')
- droid.dialogSetNegativeButtonText('Salir')
- droid.dialogShow()

<!-- respuesta = droid.dialogGetResponse().result | items = droid.dialogGetSelectedItems() | if respuesta['which'] == "positive": | droid.makeToast("La ciudad seleccionada es: %s " %ciudades[int(items[1][0])]) | time.sleep(2) | else: | droid.makeToast("Saliendo del programa") | time.sleep(2) -->

---

## Examples: Single Selection 2

---

## Examples: Multiple Selection

- #!/usr/bin/env python
- import android, time
- droid = android.Android()
- titulo = "Seleccione las ciudades de su preferencia"
- ciudades = ['Valencia','Barquisimeto','Merida','Caracas','Maracaibo','Maracay','Margarita']
- droid.dialogCreateAlert(titulo)
- droid.dialogSetMultiChoiceItems(ciudades)
- droid.dialogSetPositiveButtonText('Seleccionar')
- droid.dialogSetNegativeButtonText('Salir')
- droid.dialogShow()

<!-- respuesta = droid.dialogGetResponse().result | items = droid.dialogGetSelectedItems() | if respuesta['which'] == "positive": | if len(items[1]) == 0: | droid.dialogCreateAlert("No se selecciono ciudad alguna") | elif len(items[1]) &gt; 0: | lista = [] | texto = "" | cantidad = len(items[1]) | c = 1 | for i in items[1]: | lista.append(ciudades[int(i)]) | if c &lt;&gt; cantidad: | texto = texto + ciudades[int(i)] + "," | else: | texto = texto + ciudades[int(i)] | c = c+1 | droid.dialogCreateAlert("Ciudades seleccionada: %s" %texto) | else: | droid.dialogCreateAlert("Saliendo de la aplicacion") | droid.dialogSetPositiveButtonText('Aceptar') | droid.dialogShow() -->

---

## Examples: Multiple Selection

---

## Examples: Multiple Selection

---

## Examples: Webview

- &lt;html&gt;
- &lt;head&gt;
- &lt;title&gt;Text to Speech&lt;/title&gt;
- &lt;script&gt;
- var droid = new Android();
- var speak = function() {
- droid.postEvent("say", document.getElementById("say").value); }
- &lt;/script&gt;
- &lt;/head&gt;
- &lt;body&gt;

<!-- &lt;form onsubmit="speak(); return false;"&gt; | &lt;label for="say"&gt;que le gustaria decir?&lt;/label&gt; | &lt;input type="text" id="say" /&gt; | &lt;input type="submit" value="Speak" /&gt; | &lt;/form&gt; | &lt;/body&gt; | &lt;/html&gt; -->

---

## Examples: Webview

- import android
- droid = android.Android()
- droid.webViewShow('file:///sdcard/sl4a/scripts/text_to_speech2.html')
- while True:
- result = droid.waitForEvent('say').result
- droid.ttsSpeak(result['data'])

---

## Examples: Webview

---

## Examples: Webview

---

## More Examples

- Remote execution of Python scripts on a mobile phone:
- Phone location on Google Maps
- http://ernesto-ecrespo.blogspot.com/2011/01/aplicacion-que-muestra-las-coordenadas.html
- Capturing phone location data from Linux
- http://ernesto-ecrespo.blogspot.com/2010/12/capturar-la-ubicacion-del-celular.html
- Retrieving battery status information
- http://ernesto-ecrespo.blogspot.com/2010/12/obtener-informacion-del-estado-de-la.html
- Managing text messages from Linux
- http://ernesto-ecrespo.blogspot.com/2010/12/manejar-los-mensajes-de-texto-del.html
- Sending text messages from Android with Python

<!-- http://ernesto-ecrespo.blogspot.com/2010/06/enviar-mensajes-de-texto-desde-android.html | Sending email from Android with Python | http://ernesto-ecrespo.blogspot.com/2010/06/enviar-correo-desde-android-con-python.html | More examples on the official page | http://code.google.com/p/android-scripting/wiki/Tutorials -->

---

## References:

- Wikipedia
- http://es.wikipedia.org/wiki/Android
- Official Android site
- http://developer.android.com/guide/basics/what-is-android.html
- Official SL4A site
- http://code.google.com/p/android-scripting/
- Presentation "Programando en Android" by Matias Bordese at PyAr
- http://python.org.ar/pyar/Charlas#Programando_Python_en_Android
- Ernesto Crespo's Blog
- http://ernesto-ecrespo.blogspot.com/search/label/Android
