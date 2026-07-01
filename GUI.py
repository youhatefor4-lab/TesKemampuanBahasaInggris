from kivy.app import App
from kivy.uix.boxlayout import BoxLayout

class MainLayout(BoxLayout):
    pass

class TesApp(App):
    def build(self):
        return MainLayout()

TesApp().run()