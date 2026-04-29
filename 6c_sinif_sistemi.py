import customtkinter as ctk
import requests
import webbrowser
from threading import Thread

# AYARLAR - Kendi linklerini buraya ekleyebilirsin
SCRIPT_URL = "https://script.google.com/macros/s/AKfycby7hGgSK_jUjwe3KOad2nYPXu0tyGSeOvpwNbR6iAXY5uE9YcsVQ34LyeV1gK1sEJhkqQ/exec"
SHEET_EDIT_URL = "https://docs.google.com/spreadsheets/" 

class SinifSistemi(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("6/C Sınıf Yönetim Sistemi")
        self.after(0, lambda: self.state('zoomed'))
        
        # Tema Ayarları
        ctk.set_appearance_mode("dark") 
        ctk.set_default_color_theme("blue")

        # Grid Düzeni
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Yan Menü
        self.navigation_frame = ctk.CTkFrame(self, corner_radius=0)
        self.navigation_frame.grid(row=0, column=0, sticky="nsew")
        self.navigation_frame.grid_rowconfigure(6, weight=1)

        self.logo_label = ctk.CTkLabel(self.navigation_frame, text="6/C PANELİ", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=20)

        self.btn_home = ctk.CTkButton(self.navigation_frame, text="Ana Sayfa", command=self.home_event, fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"), anchor="w")
        self.btn_home.grid(row=1, column=0, sticky="ew")

        self.btn_stu = ctk.CTkButton(self.navigation_frame, text="Öğrenciler", command=self.student_event, fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"), anchor="w")
        self.btn_stu.grid(row=2, column=0, sticky="ew")

        self.btn_news = ctk.CTkButton(self.navigation_frame, text="Duyurular", command=self.news_event, fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"), anchor="w")
        self.btn_news.grid(row=3, column=0, sticky="ew")

        self.btn_exam = ctk.CTkButton(self.navigation_frame, text="Sınavlar", command=self.exam_event, fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"), anchor="w")
        self.btn_exam.grid(row=4, column=0, sticky="ew")

        self.btn_sched = ctk.CTkButton(self.navigation_frame, text="Ders Programı", command=self.schedule_event, fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"), anchor="w")
        self.btn_sched.grid(row=5, column=0, sticky="ew")

        self.btn_admin = ctk.CTkButton(self.navigation_frame, text="Personel Girişi", command=self.login_window)
        self.btn_admin.grid(row=7, column=0, padx=20, pady=20)

        # Sayfalar
        self.home_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent") # Verilerin görüneceği alan

        # Ana Sayfa İçeriği
        self.welcome_label = ctk.CTkLabel(self.home_frame, text="6/C Sınıf Sistemine Hoş Geldiniz", font=ctk.CTkFont(size=24, weight="bold"))
        self.welcome_label.pack(pady=(100, 20))
        self.info_label = ctk.CTkLabel(self.home_frame, text="Sol menüyü kullanarak verilere ulaşabilirsiniz.\nVeriler Google Sheets üzerinden anlık çekilir.", font=ctk.CTkFont(size=14))
        self.info_label.pack(pady=10)

        self.show_frame("home")

    def show_frame(self, name):
        self.home_frame.grid_forget()
        self.main_frame.grid_forget()
        if name == "home":
            self.home_frame.grid(row=0, column=1, sticky="nsew")
        else:
            self.main_frame.grid(row=0, column=1, sticky="nsew")

    def home_event(self): self.show_frame("home")
    
    def student_event(self):
        self.show_frame("main")
        Thread(target=self.get_data, args=("Ogrenciler",)).start()

    def news_event(self):
        self.show_frame("main")
        Thread(target=self.get_data, args=("Duyurular",)).start()

    def exam_event(self):
        self.show_frame("main")
        Thread(target=self.get_data, args=("Sinavlar",)).start()

    def schedule_event(self):
        self.show_frame("main")
        for widget in self.main_frame.winfo_children(): widget.destroy()
        txt = "DERS PROGRAMI (HAFTALIK)\n" + "-"*30 + "\nPZT: Kuran, Mat, Sosyal, Türkçe\nSALI: TDB, PH, Reh, Mat, Fen\nÇAR: Din, Seç, Arpça, Fen\nPER: Türkçe, Beden, Görsel, Bilişim, İng\nCUMA: Türkçe, İng, Sosyal, Müzik, Mat"
        ctk.CTkLabel(self.main_frame, text=txt, font=("Courier", 16), justify="left").pack(pady=50)

    def get_data(self, page):
        for widget in self.main_frame.winfo_children(): widget.destroy()
        loading = ctk.CTkLabel(self.main_frame, text=f"{page} yükleniyor...")
        loading.pack(pady=20)
        
        try:
            r = requests.get(f"{SCRIPT_URL}?page={page}", timeout=10)
            data = r.json()
            loading.destroy()
            
            box = ctk.CTkTextbox(self.main_frame, width=600, height=500)
            box.pack(pady=20, padx=20)
            
            output = ""
            for item in data:
                if page == "Duyurular": output += f"📢 {item.get('Duyuru Metni','')}\n{'-'*40}\n"
                elif page == "Sinavlar": output += f"📅 {item.get('Sınav Adı','')} - {item.get('Tarih','')} ({item.get('Ders','')})\n"
                elif page == "Ogrenciler": output += f"👤 {item.get('No','')} - {item.get('Ad Soyad','')}\n"
            
            box.insert("0.0", output)
            box.configure(state="disabled")
        except:
            loading.configure(text="Veri çekilemedi. Bağlantıyı kontrol edin.")

    def login_window(self):
        win = ctk.CTkToplevel(self)
        win.title("Giriş")
        win.geometry("300x200")
        win.attributes("-topmost", True)
        
        u = ctk.CTkEntry(win, placeholder_text="Kullanıcı")
        u.pack(pady=10)
        p = ctk.CTkEntry(win, placeholder_text="Şifre", show="*")
        p.pack(pady=10)
        
        def check():
            if u.get() == "admin" and p.get() == "1234":
                webbrowser.open(SHEET_EDIT_URL)
                win.destroy()
            else:
                ctk.CTkLabel(win, text="Hatalı!", text_color="red").pack()
        
        ctk.CTkButton(win, text="Giriş", command=check).pack(pady=10)

if __name__ == "__main__":
    app = SinifSistemi()
    app.mainloop()