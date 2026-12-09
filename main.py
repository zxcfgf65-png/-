import math, wave, struct
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.core.audio import SoundLoader

Window.fullscreen = True
Window.borderless = True
Window.clearcolor = (1, 0, 0, 1)

try:
    from jnius import autoclass
    PythonActivity = autoclass('org.kivy.android.PythonActivity')
    View = autoclass('android.view.View')
    activity = PythonActivity.mActivity
    decor = activity.getWindow().getDecorView()
    decor.setSystemUiVisibility(
        View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY |
        View.SYSTEM_UI_FLAG_FULLSCREEN |
        View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
    )
except:
    pass

sound = None
try:
    f = wave.open("beep.wav", "w")
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(22050)
    data = b""
    for i in range(22050):
        val = int(20000 * math.sin(2 * math.pi * 1200 * i / 22050))
        data += struct.pack('h', val)
    f.writeframes(data); f.close()
    sound = SoundLoader.load("beep.wav")
    if sound: sound.loop = True
except:
    sound = None

class MyApp(App):
    def build(self):
        Window.bind(on_keyboard=self.block_back)
        layout = BoxLayout(orientation='vertical', padding=30, spacing=25)
        layout.add_widget(Label(text="مقفل 🔒", font_size=60, color=(1,1,1,1)))
        self.entry = TextInput(hint_text="كلمة السر", multiline=False, font_size=30, password=True)
        layout.add_widget(self.entry)
        self.msg = Label(text="", font_size=24, color=(1,1,0,1))
        layout.add_widget(self.msg)
        b = Button(text="فتح", font_size=30, background_color=(0,0.8,0,1))
        b.bind(on_press=self.clos)
        layout.add_widget(b)
        return layout

    def block_back(self, window, key, scancode, codepoint, modifier):
        if key == 27:
            return True
        return False

    def clos(self, instance):
        if self.entry.text == "1234567":
            if sound:
                try: sound.stop()
                except: pass
            App.get_running_app().stop()
        else:
            self.entry.text = ""
            self.msg.text = "غلط! حاول تاني"
            if sound:
                try: sound.play()
                except: pass
            try:
                from plyer import vibrator
                vibrator.vibrate(time=1)
            except: pass

MyApp().run()
