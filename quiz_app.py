import requests
import html
import random
import urllib.parse
import tkinter as tk
from tkinter import messagebox

# category ids
categories = {
    "general": 9,
    "books": 10,
    "film": 11,
    "music": 12,
    "science": 17,
    "computers": 18,
    "math": 19,
    "sports": 21,
    "history": 23
}

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Game")
        self.root.geometry("600x400")
        self.root.config(bg="#f0f0f0")

        self.topic_label = tk.Label(root, text="Enter Topic (like science, sports, etc):", bg="#f0f0f0")
        self.topic_label.pack(pady=10)

        self.topic_entry = tk.Entry(root)
        self.topic_entry.pack(pady=5)

        self.start_btn = tk.Button(root, text="Start Quiz", command=self.start_quiz)
        self.start_btn.pack(pady=10)

        self.question_label = tk.Label(root, text="", wraplength=500, font=("Arial", 14), bg="#f0f0f0")

        self.options = []
        for i in range(4):
            b = tk.Button(root, text="", width=40, command=lambda x=i: self.select_option(x))
            self.options.append(b)

        self.score_label = tk.Label(root, text="", bg="#f0f0f0")
        self.restart_btn = tk.Button(root, text="Play Again", command=self.restart)

        self.hide_quiz()

    def hide_quiz(self):
        self.question_label.pack_forget()
        for b in self.options:
            b.pack_forget()
        self.score_label.pack_forget()
        self.restart_btn.pack_forget()

    def show_quiz(self):
        self.question_label.pack(pady=20)
        for b in self.options:
            b.pack(pady=5)

    def start_quiz(self):
        topic = self.topic_entry.get().strip().lower()
        cat = categories.get(topic, 9)
        self.questions = self.fetch_questions(cat)
        if not self.questions:
            messagebox.showerror("Error", "Couldn't load questions. Try again.")
            return

        self.current = 0
        self.score = 0

        self.topic_label.pack_forget()
        self.topic_entry.pack_forget()
        self.start_btn.pack_forget()

        self.show_quiz()
        self.show_question()

    def fetch_questions(self, cat, n=10):
        try:
            url = f"https://opentdb.com/api.php?amount={n}&category={cat}&type=multiple&encode=url3986"
            res = requests.get(url).json()
            if res["response_code"] != 0:
                return []

            questions = []
            for q in res["results"]:
                que = urllib.parse.unquote(html.unescape(q['question']))
                opts = [urllib.parse.unquote(html.unescape(x)) for x in q['incorrect_answers']]
                ans = urllib.parse.unquote(html.unescape(q['correct_answer']))
                opts.append(ans)
                random.shuffle(opts)
                questions.append({"q": que, "opts": opts, "ans": ans})
            return questions
        except:
            return []

    def show_question(self):
        q = self.questions[self.current]
        self.question_label.config(text=f"Q{self.current + 1}: {q['q']}")
        for i in range(4):
            self.options[i].config(text=q['opts'][i], bg="SystemButtonFace", state=tk.NORMAL)

    def select_option(self, i):
        picked = self.options[i].cget("text")
        correct = self.questions[self.current]['ans']

        if picked == correct:
            self.options[i].config(bg="green")
            self.score += 1
        else:
            self.options[i].config(bg="red")
            for b in self.options:
                if b.cget("text") == correct:
                    b.config(bg="green")

        for b in self.options:
            b.config(state=tk.DISABLED)

        self.root.after(900, self.next_question)

    def next_question(self):
        self.current += 1
        if self.current < len(self.questions):
            self.show_question()
        else:
            self.show_score()

    def show_score(self):
        self.hide_quiz()
        self.score_label.config(text=f"Your Score: {self.score}/{len(self.questions)}")
        self.score_label.pack(pady=20)
        self.restart_btn.pack(pady=10)

    def restart(self):
        self.score_label.pack_forget()
        self.restart_btn.pack_forget()
        self.topic_label.pack(pady=10)
        self.topic_entry.pack(pady=5)
        self.start_btn.pack(pady=10)

if __name__ == "__main__":
    window = tk.Tk()
    QuizApp(window)
    window.mainloop()

