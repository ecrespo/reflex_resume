---
paginate: true
footer: "Python and Kivy · #MéridaTechMeetup 2015 · Ernesto Crespo"
---

<!-- _class: lead -->

# #MéridaTechMeetup

Cross-platform application development with Python and Kivy
Ernesto Crespo
Blog: http://blog.crespo.org.ve Blog: http://ecrespo.github.io Github: https://github.com/ecrespo
Bitbucket https://bitbucket.org/ecrespo Twitter: https://twitter.com/_seraph1

---

## #MéridaTechMeetup

- Cross-platform application development with Python and Kivy
- “Be curious. Read widely. Try new things. What people call intelligence just boils down to curiosity.” Aaron Swartz
- "Desarrollo de aplicaciones multiplataforma con python y Kivy " by Ernesto Crespo is licensed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.

---

## #MéridaTechMeetup

- Cross-platform application development with Python and Kivy
- Agenda:
- What is Kivy? Supported platforms Installation
- “Hello World!” first version “Hello World!” second version A button
- Scatter widget (drag, rotate, and scale) Video player
- Demos References Questions

---

## #MéridaTechMeetup

- What is Kivy?
- It is a library that lets you use Python to build desktop and mobile applications with multitouch support (cross-platform).

---

## #MéridaTechMeetup

- Supported platforms
- GNU/Linux (Debian, Ubuntu, Fedora, ArchLinux, etc). Raspberry Pi
- Apple iOS Apple OSX Windows
- Android

---

## #MéridaTechMeetup

- Installation
- Debian, Ubuntu, and LinuxMint
- apt- get install python- kivy python3- kivy python-kivy-examples
- With Python pip
- pip install kivy (applies to Linux in general, Windows, and Mac if pip is installed)
- Android and iOS (requires the Android SDK and NDK on the machine)
- https://bytedebugger.wordpress.com/2014/05/24/how- to- build-python- application- for-android- ios- and- desktop/

---

## #MéridaTechMeetup

- First program (Hello World, version 1):
- #!/usr/bin/env python #Import kivy import kivy
- #Validate that kivy version 1.8.0 is being used kivy.require('1.8.0')
- #Import the App class and the Label widget
- from kivy.app import App
- from kivy.uix.label import Label
- #Create the HolaApp class inheriting from App class HolaApp(App):
- #Define the build function def build(self):
- #Return the Label widget with text and font size
- return Label(text='Hola Mundo!!!', font_size=100)

<!-- if name == " main ": | #Instantiate the class and run it HolaApp().run() -->

---

## #MéridaTechMeetup

- First program (Hello World, version 2): hola2.py
- #!/usr/bin/env python #Import kivy import kivy
- #Validate that kivy version 1.8.0 is used kivy.require('1.8.0')
- #Import the App class and the Label widget
- from kivy.app import App
- from kivy.uix.label import Label
- #Create the Hola2App class inheriting from App class Hola2App(App):
- #Define the build function returning the Label widget
- #This time without arguments since it will be handled by the hola2.kv file def build(self):
- return Label()

<!-- if name == " main ": | #Instantiate Hola2App and run it. Hola2App().run() -->

---

## #MéridaTechMeetup

- First program (Hello World, version 2): hola2.kv
- # File name: hola2.kv
- #:kivy 1.8.0
- &lt;Label&gt;:
- text: 'Hola mundo v 2!' font_size:100

---

## #MéridaTechMeetup

- Second program (Button): hola3.py
- #!/usr/bin/env python #Import kivy import kivy
- #Validate that kivy version 1.8.0 is available kivy.require('1.8.0')
- #Import the App class and the Button widget
- from kivy.app import App
- from kivy.uix.button import Button
- #Create the Hola3App class inheriting from App class Hola3App(App):
- #Define the build method returning the Button widget with no arguments. def build(self):
- return Button()
- if name == " main ":

<!-- #Create an instance of the class and run it. Hola3App().run() -->

---

## #MéridaTechMeetup

- Second program (Button): hola3.kv
- # File name: hello3.kv #:kivy 1.8.0
- &lt;Button&gt;:
- text: 'Hola mundo v3!'
- font_size:100 background_color:(0,0,1,1)

---

## #MéridaTechMeetup

- Scatter behavior widget (drag, rotate, scale): hola4.py
- #!/usr/bin/env python #import kivy import kivy
- #Validate that the kivy version is 1.8.0 kivy.require('1.8.0')
- #Import the App class
- from kivy.app import App
- #Import Scatter, Label, and FloatLayout from kivy.uix.scatter import Scatter
- from kivy.uix.label import Label
- from kivy.uix.floatlayout import FloatLayout
- #Create the Hola4App class inheriting from App class Hola4App(App):
- #Define the build method def build(self):

<!-- #Instantiate the FloatLayout object f = FloatLayout() | #Instantiate the Scatter object s = Scatter() | #Instantiate the Label object with text and size. l = Label(text="Hola v4",font_size=100) | #Add the scatter widget instance to FloatLayout f.add_widget(s) | #Add the Label widget to Scatter | s.add_widget(l) | #Return the FloatLayout instance return f | if name == " main ": | #Call run on the Hola4App object instance Hola4App().run() -->

---

## #MéridaTechMeetup

- Video Player: video.py
- #Import kivy and validate version 1.8.0 import kivy
- kivy.require('1.8.0')
- #Import the App class from kivy.app import App
- #Import Button, Widget, and VideoPlayer from kivy.uix.button import Button
- from kivy.uix.widget import Widget
- from kivy.uix.videoplayer import VideoPlayer
- #Instantiate Widget and Button. parent= Widget()
- button= Button()

---

## #MéridaTechMeetup

- Video Player: video.py
- #Create the MyApp class inheriting from App class MyApp(App):
- #Define the build method. def build(self):
- #Instantiate Button with its text and font size. button = Button(text='Reproductor Video', font_size=14)
- #Bind the on_button_press function to the button's on_press argument button.bind(on_press=on_button_press)
- #Add button to the parent instance parent.add_widget(button) #adds the button #Return parent
- return parent

---

## #MéridaTechMeetup

- Video Player: video.py
- #Define the on_button_press function def on_button_press(self):
- #Create the VideoPlayer instance passing the video source, #state, and allow_stretch=True option.
- video= VideoPlayer(source='Tribus- SethGodin.webm', state='play',options={'allow_stretch': True})
- #Add the video to the parent instance parent.add_widget(video) #add videoplayer #Return parent
- return parent
- if name == ' main ': MyApp().run()

---

## #MéridaTechMeetup

- Demos!!

---

## #MéridaTechMeetup

- References:
- How to build an app for Android, iOS, and desktop
- https://bytedebugger.wordpress.com/2014/05/24/how-to-build-python-application-for-android-ios-and-desktop/
- How to build a Python app for Android with Ubuntu and Buildozer
- https://kivyspacegame.wordpress.com/2014/06/30/tutorial-how-to-build-python-for-android-with-ubuntu-and-buildozer/
- Python for Android (using the accelerometer):
- https://bytedebugger.wordpress.com/2014/07/17/python-for-android-tutorial-1-using-the-accelerometer/
- Python for Android (taking a photo):
- https://bytedebugger.wordpress.com/2015/01/11/python-for-android-tutorial-3-user-interface-with-kivy-designer/
- Python for Android (User interface with Kivy Designer):

<!-- https://bytedebugger.wordpress.com/2015/01/11/python-for-android-tutorial-3-user-interface-with-kivy-designer/ | Python for Android (Creating a game with Kivy): | https://bytedebugger.wordpress.com/2015/01/24/python-for-android-tutorial-5-our-first-mobile-game-with-kivy/ | Debugging code with Android Studio: | https://bytedebugger.wordpress.com/2015/01/17/python-for-android-tutorial-4-debugging-your-code-with-android-studio/ | Kivy projects: | https://github.com/kivy/kivy/wiki/List-of-Kivy-Projects | Creating an application in Kivy: | http://archlinux.me/dusty/2013/08/26/creating-an-application-in-kivy-part- 9/ -->

---

## #MéridaTechMeetup

- Questions?
- Download the presentation:
- http://www.slideshare.net/ecrespo/desarrollo- de- aplicaciones-multiplataforma- con- python-y- kivy Blog: http://blog.crespo.org.ve/search/label/kivy
