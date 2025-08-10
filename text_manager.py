import random
import time
import tkinter as tk

list_of_facts = ["The Earth rotates at about 1,000 miles per hour, yet we don't feel it. That's because everything "
                 "around us moves at the same constant speed-our atmosphere, oceans, and even us.",

                 "Winston Churchill once said, 'Success is not final, failure is not fatal: It is the courage to "
                 "continue that counts.' A timeless reminder of persistence.",

                 "Octopuses have three hearts and blue blood. Two hearts pump blood to the gills, while the third "
                 "pumps it to the rest of the body. When they swim, the heart stops.",

                 "The Eiffel Tower can grow over six inches during summer due to the expansion of iron from heat. "
                 "It's a small but measurable effect of thermal physics.",

                 "Leonardo da Vinci could write with one hand and draw with the other at the same time. He was a "
                 "left-hander, inventor, and visionary far ahead of his time.",

                 "Albert Einstein didn't speak until he was four years old. His parents worried, but he later "
                 "revolutionized science with his theory of relativity",

                 "Bananas are berries, but strawberries aren't. In botanical terms, bananas meet the criteria for "
                 "berries, while strawberries do not.",

                 "Every snowflake is unique. Their individual crystal structures form based on temperature and "
                 "humidity as they fall through the atmosphere.",

                 "Jellyfish have survived five mass extinctions. Some species are biologically immortal, meaning they "
                 "can revert back to their earliest form.",

                 "There are more stars in the universe than grains of sand on Earth. Estimates suggest over 100 "
                 "billion galaxies, each with billions of stars.",

                 "Lightning is five times hotter than the surface of the sun. A bolt can reach 30,000 Kelvin, "
                 "enough to cause air to explode in thunder.",

                 "Owls can rotate their heads 270 degrees. Their necks have extra vertebrae and special arteries to "
                 "prevent blood loss during movement."]


class TextManager:
    def __init__(self, canvas, window, input_text):
        self.input_text = input_text
        self.canvas = canvas
        self.window = window
        self.sample_text = random.choice(list_of_facts)
        self.start_time = None
        self.end_time = None
        self.time_elapsed = None
        self.canvas_text_id = None
        self.result_id = None

    def display_text(self, event=None):
        self.input_text.delete("1.0", tk.END)
        self.start_time = time.time()
        self.canvas_text_id = self.canvas.create_text(600, 50,
                                                      text=self.sample_text,
                                                      fill="black",
                                                      anchor="n",
                                                      font=("courier", 20, "normal"),
                                                      width=1000,
                                                      justify="left")
        self.input_text.bind("<Return>", self.end_run)
        return "break"

    def end_run(self, event=None):
        self.end_time = time.time()
        self.time_elapsed = self.end_time - self.start_time

        user_input = self.input_text.get("1.0", tk.END)

        self.check_correct_words(user_input)
        self.input_text.bind("<Return>", self.reset)

        return "break"

    def check_correct_words(self, user_input):
        correct_word_count = 0
        correct_word_list = self.sample_text.split()
        user_word_list = user_input.split()

        for index in range(len(user_word_list)):
            if correct_word_list[index] == user_word_list[index]:
                correct_word_count += 1

        if user_word_list:
            output_string = (f"Words Per Minute: {int((correct_word_count * 60) / self.time_elapsed)}\nCorrect Words:"
                             f" {correct_word_count}\nAccuracy:"
                             f" {round(correct_word_count / len(user_word_list) * 100, 2)}")
        else:
            output_string = "Try Again"

        self.result_id = self.canvas.create_text(600, 450,
                                                 text=output_string,
                                                 fill="black",
                                                 anchor="n",
                                                 font=("courier", 20, "normal"),
                                                 width=1000,
                                                 justify="left")

    def reset(self, event=None):
        self.canvas.delete(self.canvas_text_id, self.result_id)
        self.input_text.delete("1.0", tk.END)
        self.sample_text = random.choice(list_of_facts)

        self.input_text.bind("<Return>", self.display_text)

        return "break"
