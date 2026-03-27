import customtkinter as ctk
import time

# Appearance Settings
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class GlassyCpsApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Neon Glass CPS Meter")
        self.geometry("450x550")
        self.resizable(False, False)

        # Variables
        self.click_count = 0
        self.is_test_active = False
        self.time_limit = 5.0
        self.time_left = self.time_limit
        self.start_time = 0

        # --- UI ELEMENTS ---
        # Title
        self.title_label = ctk.CTkLabel(self, text="CPS ANALYZER", font=("Orbitron", 28, "bold"), text_color="#00D4FF")
        self.title_label.pack(pady=(20, 10))

        # Glass-like Frame for Settings
        self.settings_frame = ctk.CTkFrame(self, fg_color="gray15", border_width=2, border_color="gray25")
        self.settings_frame.pack(pady=10, padx=30, fill="x")

        self.time_info_label = ctk.CTkLabel(self.settings_frame, text=f"Duration: {self.time_limit}s", font=("Roboto", 14))
        self.time_info_label.pack(pady=(5, 0))

        self.time_slider = ctk.CTkSlider(self.settings_frame, from_=1, to=30, number_of_steps=29, command=self.update_limit)
        self.time_slider.set(5)
        self.time_slider.pack(pady=10, padx=20)

        # Counter Display
        self.score_label = ctk.CTkLabel(self, text="0", font=("Roboto", 90, "bold"), text_color="#3B8ED0")
        self.score_label.pack(pady=10)

        self.timer_label = ctk.CTkLabel(self, text=f"Time Left: {self.time_left:.1f}s", font=("Roboto", 18, "italic"), text_color="gray60")
        self.timer_label.pack()

        # Main Interaction Button (The "Neon" Button)
        self.click_button = ctk.CTkButton(self, text="START CLICKING", font=("Roboto", 22, "bold"),
                                          height=100, width=350, corner_radius=15,
                                          fg_color="#1f538d", hover_color="#2d72c4",
                                          border_width=2, border_color="#3B8ED0",
                                          command=self.on_click)
        self.click_button.pack(pady=30)

        # Reset Button
        self.reset_button = ctk.CTkButton(self, text="Reset Engine", command=self.reset_app,
                                           fg_color="transparent", border_width=1, text_color="gray")
        self.reset_button.pack(pady=5)

    def update_limit(self, value):
        if not self.is_test_active:
            self.time_limit = round(float(value))
            self.time_left = self.time_limit
            self.time_info_label.configure(text=f"Duration: {self.time_limit}s")
            self.timer_label.configure(text=f"Time Left: {self.time_left:.1f}s")

    def animate_timer(self):
        if self.time_left > 0 and self.is_test_active:
            self.time_left -= 0.1
            self.timer_label.configure(text=f"Time Left: {self.time_left:.1f}s")
            
            # Animation effect: Change color as time runs out
            if self.time_left < 2:
                self.timer_label.configure(text_color="#FF4B4B") # Red Alert
            
            self.after(100, self.animate_timer)
        elif self.time_left <= 0:
            self.finish_test()

    def on_click(self):
        if not self.is_test_active:
            self.is_test_active = True
            self.click_count = 1
            self.time_left = self.time_limit
            self.start_time = time.time()
            self.time_slider.configure(state="disabled")
            self.click_button.configure(text="HIT IT!")
            self.animate_timer()
        else:
            self.click_count += 1
        
        self.score_label.configure(text=str(self.click_count))

    def finish_test(self):
        self.is_test_active = False
        duration = time.time() - self.start_time
        cps = self.click_count / duration
        
        self.score_label.configure(text=f"{cps:.2f}")
        self.timer_label.configure(text="SESSION ENDED", text_color="#00D4FF")
        self.click_button.configure(state="disabled", text=f"CPS: {cps:.2f}")

    def reset_app(self):
        self.is_test_active = False
        self.click_count = 0
        self.time_left = self.time_limit
        self.time_slider.configure(state="normal")
        self.score_label.configure(text="0", text_color="#3B8ED0")
        self.timer_label.configure(text=f"Time Left: {self.time_left:.1f}s", text_color="gray60")
        self.click_button.configure(state="normal", text="START CLICKING")

if __name__ == "__main__":
    app = GlassyCpsApp()
    app.mainloop()
