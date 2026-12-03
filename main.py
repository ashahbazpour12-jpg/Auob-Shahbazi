import sqlite3
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout

DB = "loans.db"

class LoanApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.layout.add_widget(Label(text="مدیریت وام‌ها", size_hint_y=None, height=50, font_size=24, bold=True))
        
        form = GridLayout(cols=2, size_hint_y=None, height=250, spacing=5)
        form.add_widget(Label(text="نام بانک:"))
        self.bank_input = TextInput()
        form.add_widget(self.bank_input)
        
        form.add_widget(Label(text="مبلغ وام:"))
        self.amount_input = TextInput(input_type='number')
        form.add_widget(self.amount_input)
        
        form.add_widget(Label(text="سود سالانه (٪):"))
        self.rate_input = TextInput(input_type='number')
        form.add_widget(self.rate_input)
        
        form.add_widget(Label(text="تعداد اقساط:"))
        self.term_input = TextInput(input_type='number')
        form.add_widget(self.term_input)
        
        self.layout.add_widget(form)
        
        btn = Button(text="ثبت وام", size_hint_y=None, height=50, background_color=(0, 0.6, 0, 1))
        btn.bind(on_press=self.save_loan)
        self.layout.add_widget(btn)
        
        self.scroll = ScrollView()
        self.loans_list = GridLayout(cols=1, spacing=5, size_hint_y=None)
        self.loans_list.bind(minimum_height=self.loans_list.setter('height'))
        self.scroll.add_widget(self.loans_list)
        self.layout.add_widget(self.scroll)
        
        self.load_loans()
        return self.layout

    def save_loan(self, instance):
        bank = self.bank_input.text
        try:
            amount = float(self.amount_input.text)
            rate = float(self.rate_input.text)
            term = int(self.term_input.text)
            if not bank or amount <= 0 or term <= 0:
                return
        except ValueError:
            return
            
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("CREATE TABLE IF NOT EXISTS loans_kivy(id INTEGER PRIMARY KEY, bank TEXT, amount REAL, rate REAL, term INTEGER)")
        c.execute("INSERT INTO loans_kivy (bank, amount, rate, term) VALUES (?, ?, ?, ?)", (bank, amount, rate, term))
        conn.commit()
        conn.close()
        
        self.bank_input.text = ""
        self.amount_input.text = ""
        self.rate_input.text = ""
        self.term_input.text = ""
        self.load_loans()

    def load_loans(self):
        self.loans_list.clear_widgets()
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("CREATE TABLE IF NOT EXISTS loans_kivy(id INTEGER PRIMARY KEY, bank TEXT, amount REAL, rate REAL, term INTEGER)")
        c.execute("SELECT * FROM loans_kivy")
        rows = c.fetchall()
        conn.close()
        
        for row in rows:
            text = f"بانک: {row[1]} | مبلغ: {row[2]:,.0f} | سود: {row[3]}% | اقساط: {row[4]}"
            lbl = Label(text=text, size_hint_y=None, height=40, font_name='Tahoma')
            self.loans_list.add_widget(lbl)

if __name__ == '__main__':
    LoanApp().run()
