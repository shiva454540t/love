from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.graphics import Color, Ellipse, Rectangle, Line
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.core.audio import SoundLoader
from kivy.core.text import LabelBase
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.properties import NumericProperty
import math, random

# --- CONFIG ---
FONT_NAME = 'DancingScript'
try:
    LabelBase.register(name=FONT_NAME, fn_regular='DancingScript-VariableFont_wght.ttf')
    ACTIVE_FONT = FONT_NAME
except:
    ACTIVE_FONT = 'Roboto'

# --- SHARED HEART BUTTON ---
class HeartButton(Button):
    scale_val = NumericProperty(1.0)
    def __init__(self, **kwargs):
        self.invisible_mode = kwargs.pop('invisible_mode', False)
        super().__init__(**kwargs)
        self.font_name = ACTIVE_FONT
        self.background_normal = ''; self.background_color = (0, 0, 0, 0)
        self.is_hovered = False
        Window.bind(on_motion=self.on_mouse_motion)
        
        if not self.invisible_mode:
            with self.canvas.before:
                self.glow_instr = Color(1, 1, 1, 0.6)
                self.heart_line = Line(points=[], width=1.8, close=True)
                self.fill_instr = Color(0.8, 0.8, 0.8, 0.15)
                self.heart_fill = Line(points=[], width=1, close=True)
            Clock.schedule_interval(self.update_rgba_flow, 1/60)
            self.bind(center=self.update_heart, size=self.update_heart, scale_val=self.update_heart)

    def on_mouse_motion(self, window, etype, motionevent):
        if self.collide_point(*motionevent.pos):
            if not self.is_hovered: Window.set_system_cursor('hand'); self.is_hovered = True
        else:
            if self.is_hovered: Window.set_system_cursor('arrow'); self.is_hovered = False

    def collide_point(self, x, y):
        if not super().collide_point(x, y): return False
        cx, cy = self.center; nx, ny = (x - cx), (y - cy)
        scale = (min(self.width, self.height) / 45.0) * self.scale_val
        if scale == 0: return False
        return ((nx/scale)**2 + (1.2 * (ny/scale) - 0.7 * abs(nx/scale)**0.5)**2) < 180

    def update_rgba_flow(self, dt):
        t = Clock.get_boottime()
        self.glow_instr.rgba = [(math.sin(t * 1.2) + 1)/2, (math.sin(t * 1.5 + 2) + 1)/2, (math.sin(t * 1.8 + 4) + 1)/2, 0.9]

    def update_heart(self, *args):
        if self.invisible_mode: return
        cx, cy = self.center; scale = (min(self.width, self.height) / 45.0) * self.scale_val
        pts = []
        for i in range(0, 630, 20):
            t = i / 100.0
            pts.extend([cx + 16 * math.sin(t)**3 * scale, cy + (13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)) * scale])
        self.heart_line.points = pts; self.heart_fill.points = pts

    def on_press(self): Animation(scale_val=0.8, d=0.1).start(self)
    def on_release(self): Animation(scale_val=1.0, d=0.1).start(self)

# --- BASE SCREEN WITH STARS ---
class StarryScreen(Screen):
    def on_enter(self, *args):
        self.layout = FloatLayout(); self.add_widget(self.layout)
        with self.layout.canvas.before:
            Color(0, 0, 0.05, 1); Rectangle(pos=(0, 0), size=Window.size)
            self.stars = []
            for _ in range(400):
                c = Color(1, 1, 1, random.uniform(0.3, 0.8))
                s = Ellipse(pos=(random.random()*Window.width, random.random()*Window.height), size=(1.5, 1.5))
                self.stars.append({'obj': s, 'color': c, 'speed': random.uniform(0.3, 1.2), 'x_pct': random.random(), 'y': random.random()*Window.height, 'twinkle': random.uniform(0.05, 0.2)})
        Clock.schedule_interval(self.update_stars, 1/60)

    def update_stars(self, dt):
        for s in self.stars:
            s['y'] = (s['y'] - s['speed']) % Window.height
            s['obj'].pos = (s['x_pct'] * Window.width, s['y'])
            s['color'].a = 0.3 + 0.6 * math.sin(Clock.get_boottime() / s['twinkle'])

# --- SUB-GAME SCREENS ---
class HuntScreen(StarryScreen):
    def on_enter(self, *args):
        super().on_enter()
        self.layout.add_widget(Label(text="Star Hunt Game Coming Soon", font_size='30sp', font_name=ACTIVE_FONT))
        self.layout.add_widget(HeartButton(text="Back", size_hint=(None,None), size=(80,80), pos_hint={'x':0.02,'y':0.02}, on_release=lambda x: setattr(self.manager, 'current', 'second_screen')))

class FireScreen(StarryScreen):
    def on_enter(self, *args):
        super().on_enter()
        self.layout.add_widget(Label(text="Heart Fireworks Coming Soon", font_size='30sp', font_name=ACTIVE_FONT))
        self.layout.add_widget(HeartButton(text="Back", size_hint=(None,None), size=(80,80), pos_hint={'x':0.02,'y':0.02}, on_release=lambda x: setattr(self.manager, 'current', 'second_screen')))

class NoteScreen(StarryScreen):
    def on_enter(self, *args):
        super().on_enter()
        self.layout.add_widget(Label(text="Romantic Oracle Coming Soon", font_size='30sp', font_name=ACTIVE_FONT))
        self.layout.add_widget(HeartButton(text="Back", size_hint=(None,None), size=(80,80), pos_hint={'x':0.02,'y':0.02}, on_release=lambda x: setattr(self.manager, 'current', 'second_screen')))

class ShiftScreen(StarryScreen):
    def on_enter(self, *args):
        super().on_enter()
        self.layout.add_widget(Label(text="Galaxy Shift Coming Soon", font_size='30sp', font_name=ACTIVE_FONT))
        self.layout.add_widget(HeartButton(text="Back", size_hint=(None,None), size=(80,80), pos_hint={'x':0.02,'y':0.02}, on_release=lambda x: setattr(self.manager, 'current', 'second_screen')))

# --- MAIN SCREENS ---
class ConfettiScreen(Screen):
    main_heart_scale = NumericProperty(15)
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = FloatLayout(); self.add_widget(self.layout)
        self.rainbow = [(1,0,0,1), (1,0.5,0,1), (1,1,0,1), (0,1,0,1), (0,0,1,1), (0.3,0,0.5,1)]
        self.color_idx = 0
        self.sound = SoundLoader.load('love_song.mp3')
        if self.sound: (self.sound.play(), setattr(self.sound, 'loop', True))

        with self.layout.canvas.before:
            Color(0, 0, 0.05, 1); Rectangle(pos=(0, 0), size=Window.size)
            self.stars = []
            for _ in range(600):
                c = Color(1, 1, 1, random.uniform(0.3, 0.9))
                s = Ellipse(pos=(random.random()*Window.width, random.random()*Window.height), size=(1.5, 1.5))
                self.stars.append({'obj': s, 'color': c, 'speed': random.uniform(0.3, 1.5), 'x_pct': random.random(), 'y': random.random()*Window.height, 'twinkle': random.uniform(0.02, 0.1)})
        
        with self.layout.canvas:
            Color(1, 0.2, 0.4, 0.1); self.main_glow = Line(points=[], width=10, close=True)
            Color(1, 0.1, 0.3, 0.8); self.main_heart = Line(points=[], width=3, close=True)

        self.center_label = Label(text="I LOVE YOU", font_size=Window.height/12, pos_hint={'center_x': 0.5, 'center_y': 0.5}, font_name=ACTIVE_FONT, bold=True, italic=True)
        with self.center_label.canvas.before: self.text_color_instr = Color(1, 0, 0, 1)
        self.layout.add_widget(self.center_label)
        
        self.petals = []
        for _ in range(30):
            with self.layout.canvas:
                Color(1, 0.4, 0.6, 0.4)
                self.petals.append({'line': Line(points=[], width=0.8, close=True), 'x': random.random()*Window.width, 'y': random.random()*Window.height, 'speed': random.uniform(0.6, 1.5), 'size': random.uniform(0.02, 0.05)})

        self.layout.add_widget(HeartButton(text="Letter", size_hint=(None,None), size=(90,90), pos_hint={'right':0.98,'y':0.02}, on_release=lambda x: setattr(self.manager, 'current', 'second_screen')))
        self.layout.add_widget(HeartButton(text="Mute", size_hint=(None,None), size=(85,85), pos_hint={'top':.98,'x':.02}, on_release=self.toggle_mute))

        self.click_trigger = HeartButton(size_hint=(None, None), size=(300, 300), pos_hint={'center_x': 0.5, 'center_y': 0.5}, invisible_mode=True)
        self.click_trigger.bind(on_release=self.show_romantic_message); self.layout.add_widget(self.click_trigger)

        Clock.schedule_interval(self.update, 1/60); Clock.schedule_interval(self.cycle, 0.5)

    def cycle(self, dt):
        self.color_idx = (self.color_idx + 1) % len(self.rainbow)
        self.text_color_instr.rgba = self.rainbow[self.color_idx]

    def show_romantic_message(self, instance):
        msgs = ["You are my stars.", "My heart is yours.", "Magic in your eyes."]
        msg = Label(text=random.choice(msgs), font_size='22sp', pos_hint={'center_x': random.uniform(0.2, 0.8), 'center_y': random.uniform(0.3, 0.7)}, color=(1, 1, 1, 0), font_name=ACTIVE_FONT)
        self.layout.add_widget(msg)
        Animation(color=(1,1,1,1), duration=1).start(msg)
        Clock.schedule_once(lambda d: self.layout.remove_widget(msg), 3)

    def update(self, dt):
        for s in self.stars:
            s['y'] = (s['y'] - s['speed']) % Window.height
            s['obj'].pos = (s['x_pct'] * Window.width, s['y'])
            s['color'].a = 0.4 + 0.5 * math.sin(Clock.get_boottime() / s['twinkle'])
        cx, cy = Window.center; pts = []
        for i in range(0, 630, 20):
            t = i / 100.0; pts.extend([cx + 16*math.sin(t)**3*self.main_heart_scale, cy + (13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))*self.main_heart_scale])
        self.main_heart.points = pts; self.main_glow.points = pts
        for p in self.petals:
            p['y'] -= p['speed']; p['y'] = Window.height if p['y'] < -50 else p['y']
            scale = p['size'] * 20
            p['line'].points = [p['x'] + (16*math.sin(i/100.0)**3*scale) if j==0 else p['y'] + (13*math.cos(i/100.0)-5*math.cos(2*i/100.0)-2*math.cos(3*i/100.0)-math.cos(4*i/100.0))*scale for i in range(0, 630, 60) for j in range(2)]

    def toggle_mute(self, instance):
        if self.sound: self.sound.volume = 0 if self.sound.volume > 0 else 1

class SecondScreen(StarryScreen):
    def on_enter(self, *args):
        super().on_enter()
        self.petals = []
        for _ in range(25):
            with self.layout.canvas:
                Color(1, 0.5, 0.6, 0.4)
                self.petals.append({'line': Line(points=[], width=0.8, close=True), 'x': random.random()*Window.width, 'y': random.random()*Window.height, 'speed': random.uniform(0.6, 1.5), 'size': random.uniform(0.02, 0.05)})

        self.full_letter_text = "My Dearest,\n\nWords fall short. You are my quiet peace.\nThank you for being my soulmate.\n\nAlways yours."
        self.letter_label = Label(text="", halign='center', pos_hint={'center_x': 0.5, 'center_y': 0.5}, font_name=ACTIVE_FONT, font_size='35sp')
        self.layout.add_widget(self.letter_label)

        # BUTTONS CONNECTED TO NEW SCREENS
        btns = [('Hunt', 0.02, 0.98, 'hunt_screen'), ('Fire', 0.98, 0.98, 'fire_screen'), 
                ('Note', 0.02, 0.02, 'note_screen'), ('Shift', 0.98, 0.02, 'shift_screen')]
        for text, x_val, y_val, screen_name in btns:
            pos = {'x' if x_val<0.5 else 'right': x_val, 'y' if y_val<0.5 else 'top': y_val}
            b = HeartButton(text=text, size_hint=(None,None), size=(75,75), pos_hint=pos)
            b.bind(on_release=lambda x, sn=screen_name: setattr(self.manager, 'current', sn))
            self.layout.add_widget(b)
        
        self.back_btn = HeartButton(text="Back", size_hint=(None, None), size=(85, 85), pos_hint={'center_x': 0.5, 'y': 0.02})
        self.back_btn.bind(on_release=lambda x: setattr(self.manager, 'current', 'confetti_screen')); self.layout.add_widget(self.back_btn)

        self.letter_label.text = ""; self.char_index = 0
        Clock.schedule_interval(self.type_next, 0.06); Clock.schedule_interval(self.update_petals, 1/60)

    def type_next(self, dt):
        if self.char_index < len(self.full_letter_text):
            self.char_index += 1; self.letter_label.text = self.full_letter_text[:self.char_index]; return True
        return False

    def update_petals(self, dt):
        for p in self.petals:
            p['y'] -= p['speed']; p['y'] = Window.height if p['y'] < -50 else p['y']
            scale = p['size'] * 20
            p['line'].points = [p['x'] + (16*math.sin(i/100.0)**3*scale) if j==0 else p['y'] + (13*math.cos(i/100.0)-5*math.cos(2*i/100.0)-2*math.cos(3*i/100.0)-math.cos(4*i/100.0))*scale for i in range(0, 630, 60) for j in range(2)]

class LoveApp(App):
    def build(self):
        sm = ScreenManager(transition=FadeTransition())
        sm.add_widget(ConfettiScreen(name='confetti_screen'))
        sm.add_widget(SecondScreen(name='second_screen'))
        sm.add_widget(HuntScreen(name='hunt_screen'))
        sm.add_widget(FireScreen(name='fire_screen'))
        sm.add_widget(NoteScreen(name='note_screen'))
        sm.add_widget(ShiftScreen(name='shift_screen'))
        return sm

if __name__ == '__main__': LoveApp().run()
