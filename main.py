from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView

matieres = ["Analyse", "Hydraulique appliquee",
"Ecoulements surface libre", "Ecoulements en charge",
"Systemes Information"]
coefs = [2, 3, 2, 2, 2]
matieres_tp = ["Hydraulique numerique",
"Programmation Avancee", "TP Hydraulique"]
coefs_tp = [1, 2, 1]

class MoyenneApp(App):
    def build(self):
        self.inputs = []
        layout = BoxLayout(orientation="vertical",
                           padding=15, spacing=8,
                           size_hint_y=None)
        layout.bind(minimum_height=layout.setter("height"))
        layout.add_widget(Label(text="Moyenne S1 Hydraulique",
                                font_size=22, size_hint_y=None, height=40))
        for m in matieres:
            layout.add_widget(Label(text=m, size_hint_y=None, height=25))
            row = BoxLayout(size_hint_y=None, height=45, spacing=8)
            td = TextInput(hint_text="TD", input_filter="float", multiline=False)
            ex = TextInput(hint_text="Exam", input_filter="float", multiline=False)
            row.add_widget(td); row.add_widget(ex)
            layout.add_widget(row)
            self.inputs.append((td, ex))
        layout.add_widget(Label(text="Respect des normes (Exam seulement)",
                                size_hint_y=None, height=25))
        self.normes = TextInput(hint_text="Exam", input_filter="float",
                                multiline=False, size_hint_y=None, height=45)
        layout.add_widget(self.normes)
        self.tp_inputs = []
        for m in matieres_tp:
            layout.add_widget(Label(text=m + " (TP seulement)",
                                    size_hint_y=None, height=25))
            tp = TextInput(hint_text="TP", input_filter="float",
                           multiline=False, size_hint_y=None, height=45)
            layout.add_widget(tp)
            self.tp_inputs.append(tp)
        btn = Button(text="Calculer", size_hint_y=None, height=55)
        btn.bind(on_press=self.calculer)
        layout.add_widget(btn)
        self.resultat = Label(text="", size_hint_y=None, height=70)
        layout.add_widget(self.resultat)
        scroll = ScrollView()
        scroll.add_widget(layout)
        return scroll

    def calculer(self, instance):
        try:
            total = 0
            for (td, ex), c in zip(self.inputs, coefs):
                moy = float(td.text) * 0.4 + float(ex.text) * 0.6
                total += moy * c
            total += float(self.normes.text) * 1
            for tp, c in zip(self.tp_inputs, coefs_tp):
                total += float(tp.text) * c
            moyenne = total / 16
            if moyenne >= 10:
                msg = "Semestre valide 30 credits"
            else:
                msg = "Moyenne inferieure a 10"
            self.resultat.text = f"Moyenne du semestre = {moyenne:.2f}\n{msg}"
        except:
            self.resultat.text = "Remplis toutes les cases"

MoyenneApp().run()