# app/ui/window.py
import tkinter as tk
import tkinter.font as tkFont
from tkinter import ttk
from PIL import Image, ImageTk
from customtkinter import *

from ..constants import (
    measure_options, temp_options, currency_options, distance_options, unit_stores,
    BG_COLOUR, TITLE_COLOUR, BUT1_COLOUR, HOVER_COLOUR, CARD_COLOUR, BODY_COLOUR
)
from ..conversions import UnitConversion
from ..data_logic import data_conv_class

import os

# UI specific constants for guaging item positioning
UNIT_BOX_1_X = 0.92
UNIT_BOX_1_Y = 0.246
UNIT_BOX_2_X = 0.92
UNIT_BOX_2_Y = 0.6

UNIT_BOX_1_X_A = 0.535
UNIT_BOX_1_Y_A = 0.246
UNIT_BOX_2_X_A = 0.535
UNIT_BOX_2_Y_A = 0.6

class conv_interface(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Unit & Currency Converter")
        self.geometry("800x500")
        self.resizable(False, False)
        self.config(bg=BG_COLOUR)
        
        # Frames
        title_frame = tk.Frame(self, bg=BG_COLOUR, height=200, width=600)
        title_frame.grid(column=0, row=0, columnspan=2)

        measure_frame = CTkFrame(self, fg_color=BUT1_COLOUR, height=245, width=230, corner_radius=10)
        measure_frame.grid(column=0, row=1, padx=30, pady=3)

        calc_frame = tk.Frame(self, bg=BG_COLOUR, height=300, width=350)
        calc_frame.grid(column=1, row=1, sticky="e")

        history_frame = CTkFrame(self, fg_color=HOVER_COLOUR, corner_radius=0, height=500, width=200)
        history_frame.grid(column=2, row=0, rowspan=2)

        # Title
        title_label = CTkLabel(title_frame, text="Unit & Currency \n Converter ", font=("Helvetica", 60, "bold"), width=12, fg_color=CARD_COLOUR, text_color=TITLE_COLOUR, corner_radius=10)
        title_label.place(relx=0.5, rely=0.5, anchor="center")

        # Measure Selection
        measure_label = CTkLabel(measure_frame, text=" Measurement Type ", fg_color=BUT1_COLOUR, 
                             text_color="white", width=20, height=20,
                             font=("Helvetica", 22, "bold"))
        measure_label.place(relx=0.5, rely=0.1, anchor="center")
        
        self.measure_combo = CTkComboBox(
                                measure_frame, 
                                values=[item for item in unit_stores],
                                width=195, 
                                state="readonly", 
                                font=("Helvetica", 12),
                                command=self.update_metric_options)
        self.measure_combo.place(relx=0.5, rely=0.3, anchor="center")

        # CALCULATION
        # From
        from_label = CTkLabel(calc_frame, text="FROM", font=("Helvetica", 16, "bold"), 
                              width=10, fg_color=BG_COLOUR, text_color=BODY_COLOUR)
        from_label.place(relx=0, rely=0.1)

        self.from_combo = CTkComboBox(calc_frame, values=[],
                               width=140, state="readonly", 
                               font=("Helvetica", 12),
                               command=self.update_unit)
        self.from_combo.place(relx=0, rely=0.2)

        self.unit_box_1 = tk.Label(calc_frame, bg=BG_COLOUR,
                             fg="black", width="2", height="2",
                             font=("Arial", 16, "bold"))
        self.unit_box_1.place(relx=UNIT_BOX_1_X, rely=UNIT_BOX_1_Y, anchor="center")

        self.calc_input = CTkEntry(calc_frame, font=("Arial", 20), state="readonly",
                                    height=45, width=100, justify="center")
        self.calc_input.place(relx=0.72, rely=0.25, anchor="center")

        # To
        to_label = CTkLabel(calc_frame, text="TO", font=("Helvetica", 16, "bold"), 
                            width=10, fg_color=BG_COLOUR, text_color=BODY_COLOUR)
        to_label.place(relx=0, rely=0.45)

        self.to_combo = CTkComboBox(calc_frame, values=[],
                               width=140, state="readonly", 
                               font=("Helvetica", 12),
                               command=self.update_unit)
        self.to_combo.place(relx=0, rely=0.55)

        self.unit_box_2 = tk.Label(calc_frame, bg=BG_COLOUR, 
                             fg="black", width="2", height="2",
                             font=("Arial", 16, "bold"))
        self.unit_box_2.place(relx=UNIT_BOX_2_X, rely=UNIT_BOX_2_Y, anchor="center")

        self.calc_output = CTkEntry(calc_frame, font=("Arial", 20), state="disabled",
                                    height=45, width=100, justify="center")
        self.calc_output.place(relx=0.72, rely=0.595, anchor="center")

        # ENTER / CLEAR BUTTONS
        enter_button = CTkButton(calc_frame, text="Enter", width=140, height=40,
                             command=self.convert, font=("Arial", 20, "bold"),
                             text_color="white", fg_color=HOVER_COLOUR)
        enter_button.place(relx=0.202, rely=0.83, anchor="center")
        self.bind("<Return>", self.convert)

        clear_button = CTkButton(calc_frame, text="Clear", width=100,
                                height=40, command=self.clear_calc,
                                font=("Arial", 20, "bold"), text_color="white", 
                                fg_color=HOVER_COLOUR)
        clear_button.place(relx=0.72, rely=0.83, anchor="center")

        # HISTORY
        history_title = CTkLabel(history_frame, text="History", font=("Helvetica", 36, "bold"), 
                              width=10, fg_color=HOVER_COLOUR, text_color="white")
        history_title.place(relx=0.06, rely=0.014)

        self.hist_list = CTkScrollableFrame(history_frame, height=416, width=116, fg_color=TITLE_COLOUR)
        self.hist_list.place(relx=0.06, rely=0.12)

        self.display_hist()     # always display current history at start

        # Icons 
        asset_path_0 = os.path.join(os.path.dirname(__file__), "assets", "sort-alt.png")
        img = Image.open(asset_path_0).convert("RGBA")
        img = img.resize((37, 37), Image.LANCZOS)
        self.two_arrow = CTkImage(img, size=(37, 37))
        self.two_arrow_label = CTkButton(
            calc_frame,
            image=self.two_arrow,
            fg_color=BG_COLOUR,
            width=37,
            height=37,
            corner_radius=8,
            text="",
            hover_color=CARD_COLOUR,
            command=self.measure_swap
        )
        self.two_arrow_label.place(relx=0.19, rely=0.4, anchor="center")

        asset_path_1 = os.path.join(os.path.dirname(__file__), "assets", "next.png")
        img = Image.open(asset_path_1).convert("RGBA")
        img = img.resize((20, 20), Image.LANCZOS)
        self.next = ImageTk.PhotoImage(img)
        self.next_label_0 = tk.Label(
            calc_frame,
            image=self.next,
            bg=BG_COLOUR,
            borderwidth=0,
            highlightthickness=0
        )
        self.next_label_1 = tk.Label(
            calc_frame,
            image=self.next,
            bg=BG_COLOUR,
            borderwidth=0,
            highlightthickness=0
        )
        self.next_label_0.place(relx=0.45, rely=0.25, anchor="center")
        self.next_label_1.place(relx=0.45, rely=0.6, anchor="center")
    
    def extract_hist(self, measure, item_from, item_to, num_from, num_to):
        try:
            self.to_combo.set(item_to)
            self.from_combo.set(item_from)
            self._set_input(num_from)
            self._set_output(num_to)
            self.unit_box_1.place(relx=UNIT_BOX_1_X, rely=UNIT_BOX_1_Y, anchor="center")  
            self.unit_box_2.place(relx=UNIT_BOX_2_X, rely=UNIT_BOX_2_Y, anchor="center")
            self.measure_combo.set(measure)

            self.unit_box_1.configure(text=unit_stores[self.measure_combo.get()][self.from_combo.get()]["symbol"])
            self.unit_box_2.configure(text=unit_stores[self.measure_combo.get()][self.to_combo.get()]["symbol"])

            # Special Cases
            if self.measure_combo.get() == "Currency":
                self.unit_box_1.place(relx=UNIT_BOX_1_X_A, rely=UNIT_BOX_1_Y_A, anchor="center")
                self.unit_box_2.place(relx=UNIT_BOX_2_X_A, rely=UNIT_BOX_2_Y_A, anchor="center")
                
            self.calc_input.configure(state="normal")
        except ValueError:
            self.calc_output.configure(text="N/A")

    def display_hist(self, item_from=None, item_to=None, num_from=None, num_to=None):
        data_load = data_conv_class()
        data_store = data_load.load_json("data/conversions.json")
        for i, entry in enumerate(data_store):
            btn = CTkButton(
                self.hist_list,
                text=f"{entry['item_from']}: {entry['num_from']} \n v \n {entry['item_to']}: {entry['num_to']}",
                height=45,
                width=110,
                corner_radius=2,
                anchor="center",
                font=("Arial", 10, "bold"),
                fg_color=BG_COLOUR,
                text_color=TITLE_COLOUR,
                hover_color=HOVER_COLOUR,
                command=lambda e=entry: self.extract_hist(e['measure'], e['item_from'], e['item_to'], e['num_from'], e['num_to'])
            )
            btn.grid(row=i, column=0, sticky="ew", padx=3, pady=4)
                
    # for configuring output box
    def _set_output(self, value: str):
        try:
            self.calc_output.configure(state="normal")
            self.calc_output.delete(0, tk.END)
            self.calc_output.insert(0, value)
            self.calc_output.configure(state="readonly")
        except ValueError:
            self.calc_output.configure(text="N/A")

    def _set_input(self, value: str):
        try:
            self.calc_input.configure(state="normal")
            self.calc_input.delete(0, tk.END)
            self.calc_input.insert(0, value)
            self.calc_input.configure(state="readonly")
        except ValueError:
            self.calc_output.configure(text="N/A")
    
    def clear_calc(self):
        try:
            self._set_output("")
            self._set_input("")
            self.calc_input.configure(state="normal")
        except ValueError:
            self.calc_output.configure(text="N/A")

    def measure_swap(self):
        try:
            #self._set_input("")
            swap_1 = self.to_combo.get()
            swap_2 = self.from_combo.get()
            unit_1 = self.unit_box_1.cget("text")
            unit_2 = self.unit_box_2.cget("text")
            num_1 = self.calc_input.get()
            num_2 = self.calc_output.get()
            self.to_combo.set(swap_2)
            self.from_combo.set(swap_1)
            self.unit_box_1.configure(text=unit_2)
            self.unit_box_2.configure(text=unit_1)
            self._set_input(num_2)
            self._set_output(num_1)
            self.calc_input.configure(state="normal")
            if swap_1 == "":
                self.calc_input.configure(state="readonly")
        except ValueError:
            self.calc_output.configure(text="N/A")

    def update_metric_options(self, event=None):
        try:
            self.calc_input.delete(0, tk.END)
            self.calc_input["state"] = "disabled"
            self.from_combo.set("")
            self.to_combo.set("")
            self.unit_box_1.config(text="")
            self.unit_box_2.config(text="")
            self._set_output("")
            choice = self.measure_combo.get()
            choice_list = []
            for item in unit_stores[choice].keys():
                choice_list.append(item)
            self.from_combo.configure(values=choice_list)
            self.to_combo.configure(values=choice_list)
            if choice == "":
                self.from_combo.configure(values=[])
                self.to_combo.configure(values=[])
                self.calc_input.configure(state="readonly")
        except ValueError:
            self.calc_output.configure(text="N/A")

    def update_unit(self, event=None):
        try:
            # Getting information
            metric_1 = self.from_combo.get()
            metric_2 = self.to_combo.get()
            measure_item = self.measure_combo.get()

            # Setting Normal Unit Location
            self.unit_box_1.place(relx=UNIT_BOX_1_X, rely=UNIT_BOX_1_Y, anchor="center")  
            self.unit_box_2.place(relx=UNIT_BOX_2_X, rely=UNIT_BOX_2_Y, anchor="center")

            # Special Cases
            if measure_item == "Currency":
                self.unit_box_1.place(relx=UNIT_BOX_1_X_A, rely=UNIT_BOX_1_Y_A, anchor="center")
                self.unit_box_2.place(relx=UNIT_BOX_2_X_A, rely=UNIT_BOX_2_Y_A, anchor="center")
            if metric_1 != "":
                self.calc_input.configure(state="normal")
            elif metric_1 == "":
                self.calc_input.delete(0, tk.END)
                self.calc_input.configure(state="readonly")
            
            # Normal Run
            for i in [metric_1]:
                for j in [metric_2]:
                    self.unit_box_1.config(text=unit_stores[measure_item][i]["symbol"])
                    self.unit_box_2.config(text=unit_stores[measure_item][j]["symbol"])
            self.calc_input.configure(state="normal")
        except ValueError:
            self.calc_output.configure(text="N/A")
        except KeyError:
            pass

    def convert(self, event=None):
        try:
            # Error Checking
            value_str = self.calc_input.get()
            if not value_str or not self.from_combo.get() or not self.to_combo.get():
                self._set_output("N/A")
                return
            
            # Calculation
            value = float(self.calc_input.get())
            converter = UnitConversion(value).make_calc(self.measure_combo.get(),
                                                        self.from_combo.get(),
                                                        self.to_combo.get())
            data_conv = data_conv_class()

            # Display + History
            self._set_output(str(converter))
            self._set_input(UnitConversion.format_calc(float(value_str), self.measure_combo.get()))
            data_conv.add_item(self.measure_combo.get(), self.from_combo.get(), self.to_combo.get(), value, converter)
            self.display_hist(self.from_combo.get(), self.to_combo.get(), value, converter)
            self.calc_input.configure(state="normal")
            
        except (ValueError, TypeError):
            self._set_output("N/A")
