import os
import re
import time
import customtkinter as ctk
from tkinter import filedialog, messagebox

ctk.set_appearance_mode("Light")
# Accent color inspired by modern dashboards (vibrant blue)
ctk.set_default_color_theme("blue")

LANG = {
    "tr": {
        "title": "Gelişmiş Yeniden Adlandırma Aracı",
        "step1": "1. Adım: Klasör ve Dosya Seçimi",
        "no_folder": "Henüz Klasör Seçilmedi",
        "btn_folder": "📂 Klasör Seç",
        "btn_toggle": "☑️ Tümünü Seç / Bırak",
        "filter_folder": "📁 Klasörler",
        "filter_word": "📄 Word",
        "filter_pdf": "📕 PDF",
        "filter_excel": "📊 Excel",
        "filter_corel": "🎨 Corel",
        "filter_jpg": "🖼️ Görüntü",
        "lbl_scroll": "Değiştirilecek Dosyaları İşaretleyin",
        "step2": "2. Adım: İsim Şablonunu Belirle",
        "lbl_desc": "Baştan Sona Şablonlu Yeni İsim \n(Numaraları sıralı artırır)",
        "placeholder": "Örn: mat-2011-01-esk",
        "btn_analyze": "🔍 Sayıları Algıla",
        "step3": "3. Adım: Hangi Sayı Artacak?",
        "lbl_radio": "Sırayla artacak sayıyı seçin",
        "btn_start": "🚀 Yeniden Adlandır!",
        "btn_undo": "↩️ Geri Al (Son İşlemi İptal Et)",
        "status_wait": "Durum: İşlem bekleniyor...",
        "status_folder_sel": "Klasör seçildi. Filtrelerden tipleri seçebilir veya ana listeden işaretleme yapabilirsiniz.",
        "err_read": "Klasör okunurken hata oluştu:\n",
        "warn_empty": "Lütfen önce bir isim şablonu yazın!",
        "warn_no_num": "Yazdığınız isimde artırılabilecek hiçbir sayı bulunamadı.",
        "found_num": "Bulunan Rakam:",
        "status_analyzed": "Sayılar algılandı. 3. Adımdan artacak sayıyı seçip Başlat butonuna basabilirsiniz.",
        "status_renaming": "Yeniden adlandırma başlatılıyor...",
        "renaming": "Değiştiriliyor",
        "success_rename": "İşlem Tamam! {count} öğe başarıyla yeniden adlandırıldı.",
        "fail_rename": "Hiçbir dosya değiştirilemedi.",
        "status_undo": "Geri alma başlatılıyor...",
        "undoing": "Eski haline getiriliyor",
        "success_undo": "Geri Alma Tamam! {count} dosya aslına döndü.",
        "choose_folder": "İşlem Yapılacak Klasörü Seçin"
    },
    "en": {
        "title": "Advanced Renaming Tool",
        "step1": "Step 1: Select Folder & Files",
        "no_folder": "No Folder Selected",
        "btn_folder": "📂 Select Folder",
        "btn_toggle": "☑️ Select / Deselect All",
        "filter_folder": "📁 Folders",
        "filter_word": "📄 Word",
        "filter_pdf": "📕 PDF",
        "filter_excel": "📊 Excel",
        "filter_corel": "🎨 Corel",
        "filter_jpg": "🖼️ Image",
        "lbl_scroll": "Select Files to Rename",
        "step2": "Step 2: Define Name Template",
        "lbl_desc": "Sequential Extracted New Name \n(Increments numbers sequentially)",
        "placeholder": "e.g., math-2011-01-old",
        "btn_analyze": "🔍 Detect Numbers",
        "step3": "Step 3: Which Number?",
        "lbl_radio": "Select the number to increment",
        "btn_start": "🚀 Rename Now!",
        "btn_undo": "↩️ Undo (Cancel Last Operation)",
        "status_wait": "Status: Waiting for action...",
        "status_folder_sel": "Folder selected. Choose types from filters or check main list.",
        "err_read": "Error reading folder:\n",
        "warn_empty": "Please type a name template first!",
        "warn_no_num": "No incrementable number found in the typed name.",
        "found_num": "Found Number:",
        "status_analyzed": "Numbers detected. Select incrementing number in Step 3 and press Start.",
        "status_renaming": "Renaming started...",
        "renaming": "Renaming",
        "success_rename": "Done! {count} items successfully renamed.",
        "fail_rename": "No files could be changed.",
        "status_undo": "Undo started...",
        "undoing": "Restoring",
        "success_undo": "Undo Done! {count} files restored.",
        "choose_folder": "Select Folder to Process"
    }
}

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.current_lang = "tr"
        
        self.title("Gelişmiş Yeniden Adlandırma Aracı")
        self.geometry("1080x780") 
        # Modern dashboard background
        self.configure(fg_color="#F4F7FB") 
        
        icon_path = "app_icon.ico"
        if os.path.exists(icon_path):
            self.iconbitmap(icon_path)
        
        self.folder_path = ""
        self.item_vars = {}
        self.matches = []
        self.rename_history = [] 
        
        # Segoe UI is great for both languages on Windows
        base_font = "Segoe UI"
        self.font_app_title = ctk.CTkFont(family=base_font, size=22, weight="bold")
        self.font_title = ctk.CTkFont(family=base_font, size=16, weight="bold")
        self.font_normal = ctk.CTkFont(family=base_font, size=14)
        self.font_bold = ctk.CTkFont(family=base_font, size=14, weight="bold")
        self.font_status = ctk.CTkFont(family=base_font, size=14, weight="bold")
        self.font_copyright = ctk.CTkFont(family=base_font, size=11, slant="italic")
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        self.card_color = "#FFFFFF" 
        self.border_rad = 20
        self.primary_color = "#4361EE" 
        self.primary_hover = "#3A56D4"
        self.secondary_color = "#E0E7FF"
        self.text_dark = "#1E293B"
        
        self.create_top_bar()
        self.create_left_panel()
        self.create_right_panel()
        self.create_bottom_panel()
        self.update_texts()

    def t(self, key, **kwargs):
        text = LANG[self.current_lang].get(key, key)
        if kwargs:
            text = text.format(**kwargs)
        return text

    def create_top_bar(self):
        top_frame = ctk.CTkFrame(self, fg_color=self.card_color, corner_radius=self.border_rad)
        top_frame.grid(row=0, column=0, columnspan=2, padx=20, pady=(20, 10), sticky="ew")
        
        self.lbl_app_title = ctk.CTkLabel(top_frame, text="", font=self.font_app_title, text_color=self.primary_color)
        self.lbl_app_title.pack(side="left", padx=20, pady=15)
        
        self.seg_lang = ctk.CTkSegmentedButton(top_frame, values=["TR", "EN"], command=self.change_language, 
                                               font=self.font_bold, selected_color=self.primary_color, 
                                               selected_hover_color=self.primary_hover,
                                               unselected_color="#555555", # Dark Grey
                                               unselected_hover_color="#777777",
                                               text_color="white") # Mümkünse içindeki yazı net okunsun
        self.seg_lang.set("TR")
        self.seg_lang.pack(side="right", padx=20, pady=15)

    def change_language(self, value):
        self.current_lang = "tr" if value == "TR" else "en"
        self.update_texts()
        self.title(self.t("title"))
        if self.folder_path:
            self.refresh_list()

    def update_texts(self):
        self.lbl_app_title.configure(text=self.t("title"))
        self.lbl_step1.configure(text=self.t("step1"))
        if not self.folder_path:
            self.folder_label.configure(text=self.t("no_folder"))
        self.btn_select.configure(text=self.t("btn_folder"))
        self.btn_toggle.configure(text=self.t("btn_toggle"))
        
        self.cb_folder.configure(text=self.t("filter_folder"))
        self.cb_word.configure(text=self.t("filter_word"))
        self.cb_pdf.configure(text=self.t("filter_pdf"))
        self.cb_excel.configure(text=self.t("filter_excel"))
        self.cb_corel.configure(text=self.t("filter_corel"))
        self.cb_jpg.configure(text=self.t("filter_jpg"))
        
        self.scroll_frame.configure(label_text=self.t("lbl_scroll"))
        
        self.lbl_step2.configure(text=self.t("step2"))
        self.lbl_desc.configure(text=self.t("lbl_desc"))
        self.entry_template.configure(placeholder_text=self.t("placeholder"))
        self.btn_analyze.configure(text=self.t("btn_analyze"))
        
        self.lbl_step3.configure(text=self.t("step3"))
        self.radio_frame.configure(label_text=self.t("lbl_radio"))
        
        self.btn_start.configure(text=self.t("btn_start"))
        self.btn_undo.configure(text=self.t("btn_undo"))
        
        # Sadece varsayılan durumda ise değiştir, aktif bir yazı varsa elleme
        if self.status_label.cget("text").startswith("Durum:") or self.status_label.cget("text").startswith("Status:"):
            self.status_label.configure(text=self.t("status_wait"))

    def create_left_panel(self):
        left_frame = ctk.CTkFrame(self, fg_color=self.card_color, corner_radius=self.border_rad)
        left_frame.grid(row=1, column=0, padx=(20, 10), pady=(10, 20), sticky="nsew")
        
        self.lbl_step1 = ctk.CTkLabel(left_frame, text="", font=self.font_title, text_color=self.primary_color)
        self.lbl_step1.pack(pady=(20, 10))
        
        self.folder_label = ctk.CTkLabel(left_frame, text="", text_color="gray", wraplength=400, font=self.font_normal)
        self.folder_label.pack(pady=(5, 10), padx=10)
        
        # Modern Buttons
        self.btn_select = ctk.CTkButton(left_frame, text="", command=self.select_folder, font=self.font_bold, 
                                        fg_color=self.primary_color, hover_color=self.primary_hover, corner_radius=8, height=40)
        self.btn_select.pack(pady=5, padx=20, fill="x")
        
        self.select_all_state = False
        self.btn_toggle = ctk.CTkButton(left_frame, text="", command=self.toggle_all, fg_color="#64748B", hover_color="#475569", 
                                        state="disabled", font=self.font_bold, corner_radius=8, height=40)
        self.btn_toggle.pack(pady=5, padx=20, fill="x")
        
        # Light filtering frame
        self.filter_frame = ctk.CTkFrame(left_frame, fg_color="#F8FAFC", corner_radius=10)
        self.filter_frame.pack(pady=10, fill="x", padx=20)
        
        self.var_filter_folder = ctk.BooleanVar(value=False)
        self.var_filter_word = ctk.BooleanVar(value=False)
        self.var_filter_pdf = ctk.BooleanVar(value=False)
        self.var_filter_excel = ctk.BooleanVar(value=False)
        self.var_filter_corel = ctk.BooleanVar(value=False)
        self.var_filter_jpg = ctk.BooleanVar(value=False)
        
        for i in range(3):
            self.filter_frame.grid_columnconfigure(i, weight=1)

        self.cb_folder = ctk.CTkCheckBox(self.filter_frame, text="", variable=self.var_filter_folder, command=lambda: self.apply_type_selection("folder", self.var_filter_folder.get()), font=self.font_normal, state="disabled", text_color=self.text_dark)
        self.cb_folder.grid(row=0, column=0, pady=8, padx=10, sticky="w")
        
        self.cb_word = ctk.CTkCheckBox(self.filter_frame, text="", variable=self.var_filter_word, command=lambda: self.apply_type_selection("word", self.var_filter_word.get()), font=self.font_normal, state="disabled", text_color=self.text_dark)
        self.cb_word.grid(row=0, column=1, pady=8, padx=10, sticky="w")
        
        self.cb_pdf = ctk.CTkCheckBox(self.filter_frame, text="", variable=self.var_filter_pdf, command=lambda: self.apply_type_selection("pdf", self.var_filter_pdf.get()), font=self.font_normal, state="disabled", text_color=self.text_dark)
        self.cb_pdf.grid(row=0, column=2, pady=8, padx=10, sticky="w")
        
        self.cb_excel = ctk.CTkCheckBox(self.filter_frame, text="", variable=self.var_filter_excel, command=lambda: self.apply_type_selection("excel", self.var_filter_excel.get()), font=self.font_normal, state="disabled", text_color=self.text_dark)
        self.cb_excel.grid(row=1, column=0, pady=8, padx=10, sticky="w")
        
        self.cb_corel = ctk.CTkCheckBox(self.filter_frame, text="", variable=self.var_filter_corel, command=lambda: self.apply_type_selection("corel", self.var_filter_corel.get()), font=self.font_normal, state="disabled", text_color=self.text_dark)
        self.cb_corel.grid(row=1, column=1, pady=8, padx=10, sticky="w")
        
        self.cb_jpg = ctk.CTkCheckBox(self.filter_frame, text="", variable=self.var_filter_jpg, command=lambda: self.apply_type_selection("jpg", self.var_filter_jpg.get()), font=self.font_normal, state="disabled", text_color=self.text_dark)
        self.cb_jpg.grid(row=1, column=2, pady=8, padx=10, sticky="w")
        
        self.scroll_frame = ctk.CTkScrollableFrame(left_frame, label_text="", label_font=self.font_bold, fg_color="#F8FAFC", corner_radius=10)
        self.scroll_frame.pack(fill="both", expand=True, padx=20, pady=(5, 20))

    def create_right_panel(self):
        right_frame = ctk.CTkFrame(self, fg_color=self.card_color, corner_radius=self.border_rad)
        right_frame.grid(row=1, column=1, padx=(10, 20), pady=(0, 20), sticky="nsew") # Üst boşluk düşürüldü
        
        self.lbl_step2 = ctk.CTkLabel(right_frame, text="", font=self.font_title, text_color=self.primary_color)
        self.lbl_step2.pack(pady=(15, 5)) # Boşluklar (Paddingler) azaltıldı ki sığabilsin
        
        self.lbl_desc = ctk.CTkLabel(right_frame, text="", text_color="gray", font=self.font_normal)
        self.lbl_desc.pack(pady=(0, 5))
        
        input_frame = ctk.CTkFrame(right_frame, fg_color="transparent")
        input_frame.pack(pady=5, fill="x", padx=30)
        
        self.entry_template = ctk.CTkEntry(input_frame, height=45, placeholder_text="", state="disabled", font=ctk.CTkFont(family="Segoe UI", size=16), corner_radius=8, fg_color="#F8FAFC", border_color="#CBD5E1")
        self.entry_template.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        self.btn_clear = ctk.CTkButton(input_frame, text="🗑️", width=50, height=45, command=self.clear_template, state="disabled", fg_color="#EF4444", hover_color="#DC2626", font=ctk.CTkFont(size=18), corner_radius=8, text_color="black")
        self.btn_clear.pack(side="right")
        
        self.btn_analyze = ctk.CTkButton(right_frame, text="", height=40, command=self.analyze_template, state="disabled", font=self.font_bold, fg_color=self.secondary_color, hover_color="#DBE2F9", text_color=self.primary_color, corner_radius=8)
        self.btn_analyze.pack(pady=10, padx=30, fill="x")
        
        self.lbl_step3 = ctk.CTkLabel(right_frame, text="", font=self.font_title, text_color=self.primary_color)
        self.lbl_step3.pack(pady=(15, 5))

        # 1. Önce en alt çerçeveyi (butonları) ekleyip tabana yapıştırıyoruz (Fixed)
        bottom_frame = ctk.CTkFrame(right_frame, fg_color="transparent")
        bottom_frame.pack(side="bottom", fill="x", padx=30, pady=(0, 20))
        
        # 1. Her ikisinin yüksekliği 50 yapıldı. (height=50)
        # 2. Yazıları siyah yapıldı. (text_color="black")
        # 3. Geri Al Butonu kırmızı (Red) yapıldı.
        self.btn_start = ctk.CTkButton(bottom_frame, text="", 
                                       command=self.start_rename, 
                                       fg_color="#10B981", hover_color="#059669", height=50, state="disabled", font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"), corner_radius=10,
                                       text_color="black")
        self.btn_start.pack(pady=(5, 5), fill="x")
        
        self.btn_undo = ctk.CTkButton(bottom_frame, text="", 
                                       command=self.undo_rename, 
                                       fg_color="#EF4444", # Sabit Kırmızı (Red)
                                       hover_color="#DC2626", height=50, state="disabled", font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"), corner_radius=10,
                                       text_color="black")
        self.btn_undo.pack(pady=(5, 5), fill="x")

        # 2. Butonlar oturduktan sonra, aradaki TÜM boşluğu doldurması için listeyi expand=True ile yerleştiriyoruz
        self.radio_frame = ctk.CTkScrollableFrame(right_frame, label_text="", label_font=self.font_bold, fg_color="#F8FAFC", corner_radius=10)
        self.radio_frame.pack(fill="both", expand=True, padx=30, pady=(5, 10))
        self.radio_var = ctk.IntVar(value=-1)

    def create_bottom_panel(self):
        container_frame = ctk.CTkFrame(self, fg_color="transparent")
        container_frame.grid(row=2, column=0, columnspan=2, padx=20, pady=(0, 10), sticky="ew")
        
        container_frame.grid_columnconfigure(0, weight=1)
        container_frame.grid_columnconfigure(1, weight=0)

        self.status_frame = ctk.CTkFrame(container_frame, fg_color="transparent")
        self.status_frame.grid(row=0, column=0, sticky="ew")
        
        self.status_label = ctk.CTkLabel(self.status_frame, text="", text_color=self.primary_color, font=self.font_status)
        self.status_label.pack(pady=(5, 5))
        
        self.progress_bar = ctk.CTkProgressBar(self.status_frame, width=700, height=12, progress_color=self.primary_color)
        self.progress_bar.pack(pady=5)
        self.progress_bar.set(0)
        self.progress_bar.pack_forget() 

        lbl_copyright = ctk.CTkLabel(container_frame, text="© 2026 SELÇUK FINDIK", font=self.font_copyright, text_color="gray")
        lbl_copyright.grid(row=0, column=1, sticky="se", padx=10)

    def select_folder(self):
        sel = filedialog.askdirectory(title=self.t("choose_folder"))
        if sel:
            self.folder_path = sel
            self.folder_label.configure(text=f"📂 {self.folder_path}", text_color=self.text_dark)
            
            # Reset filters
            self.var_filter_folder.set(False)
            self.var_filter_word.set(False)
            self.var_filter_pdf.set(False)
            self.var_filter_excel.set(False)
            self.var_filter_corel.set(False)
            self.var_filter_jpg.set(False)
            
            self.refresh_list()
            self.rename_history.clear()
            self.btn_undo.configure(state="disabled")
            
            # Unlock tools
            self.btn_toggle.configure(state="normal")
            self.cb_folder.configure(state="normal")
            self.cb_word.configure(state="normal")
            self.cb_pdf.configure(state="normal")
            self.cb_excel.configure(state="normal")
            self.cb_corel.configure(state="normal")
            self.cb_jpg.configure(state="normal")
            
            self.entry_template.configure(state="normal")
            self.btn_clear.configure(state="normal")
            self.btn_analyze.configure(state="normal")
            
            self.status_label.configure(text=self.t("status_folder_sel"), text_color=self.primary_color)

    def refresh_list(self):
        for w in self.scroll_frame.winfo_children():
            w.destroy()
            
        old_vars = self.item_vars.copy()
        self.item_vars.clear()
        
        if not self.folder_path: return
        
        try:
            items = os.listdir(self.folder_path)
            
            filter_folder = self.var_filter_folder.get()
            filter_word = self.var_filter_word.get()
            filter_pdf = self.var_filter_pdf.get()
            filter_excel = self.var_filter_excel.get()
            filter_corel = self.var_filter_corel.get()
            filter_jpg = self.var_filter_jpg.get()
            
            prioritized_items = []
            regular_items = []
            
            for item in items:
                path = os.path.join(self.folder_path, item)
                is_dir = os.path.isdir(path)
                
                is_prioritized = False
                if filter_folder and is_dir:
                    is_prioritized = True
                elif filter_word and item.lower().endswith(('.doc', '.docx')):
                    is_prioritized = True
                elif filter_pdf and item.lower().endswith('.pdf'):
                    is_prioritized = True
                elif filter_excel and item.lower().endswith(('.xls', '.xlsx')):
                    is_prioritized = True
                elif filter_corel and item.lower().endswith(('.cdr')):
                    is_prioritized = True
                elif filter_jpg and item.lower().endswith(('.jpg', '.jpeg')):
                    is_prioritized = True
                    
                if is_prioritized:
                    prioritized_items.append(item)
                else:
                    regular_items.append(item)
            
            prioritized_items.sort(key=lambda x: x.lower())
            
            def get_sort_key(filename):
                file_path = os.path.join(self.folder_path, filename)
                if os.path.isdir(file_path):
                    return (0, "", filename.lower()) 
                else:
                    name, ext = os.path.splitext(filename)
                    return (1, ext.lower(), name.lower()) 

            regular_items.sort(key=get_sort_key)
            sorted_items = prioritized_items + regular_items
            
            for item in sorted_items:
                was_checked = old_vars[item].get() if item in old_vars else False
                var = ctk.BooleanVar(value=was_checked)
                var.trace_add("write", self.check_ready_state)
                self.item_vars[item] = var
                
                is_dir = os.path.isdir(os.path.join(self.folder_path, item))
                prefix = "📁" if is_dir else "📄"
                
                cb = ctk.CTkCheckBox(self.scroll_frame, text=f"{prefix} {item}", variable=var, font=self.font_normal, text_color=self.text_dark)
                cb.pack(anchor="w", pady=4, padx=5)
                
        except Exception as e:
            messagebox.showerror("Hata / Error", f"{self.t('err_read')}{e}")

    def toggle_all(self):
        self.select_all_state = not getattr(self, "select_all_state", False)
        for var in self.item_vars.values():
            var.set(self.select_all_state)
        
        if not self.select_all_state:
            self.var_filter_folder.set(False)
            self.var_filter_word.set(False)
            self.var_filter_pdf.set(False)
            self.var_filter_excel.set(False)
            self.var_filter_corel.set(False)
            self.var_filter_jpg.set(False)
        self.check_ready_state()

    def apply_type_selection(self, target_type, state):
        for item, var in self.item_vars.items():
            path = os.path.join(self.folder_path, item)
            is_match = False
            
            if target_type == "folder" and os.path.isdir(path):
                is_match = True
            elif target_type == "word" and item.lower().endswith(('.doc', '.docx')):
                is_match = True
            elif target_type == "pdf" and item.lower().endswith('.pdf'):
                is_match = True
            elif target_type == "excel" and item.lower().endswith(('.xls', '.xlsx')):
                is_match = True
            elif target_type == "corel" and item.lower().endswith(('.cdr')):
                is_match = True
            elif target_type == "jpg" and item.lower().endswith(('.jpg', '.jpeg')):
                is_match = True
                
            if is_match:
                var.set(state)
                
        self.refresh_list()
        self.check_ready_state()

    def clear_template(self):
        self.entry_template.delete(0, 'end')
        for w in self.radio_frame.winfo_children():
            w.destroy()
        self.radio_var.set(-1)
        self.matches = []
        self.check_ready_state()

    def analyze_template(self):
        template_text = self.entry_template.get().strip()
        if not template_text:
            messagebox.showwarning("Uyarı / Warning", self.t("warn_empty"))
            return
            
        for w in self.radio_frame.winfo_children():
            w.destroy()
        self.radio_var.set(-1)
        self.matches = []
        
        matches = list(re.finditer(r'\d+', template_text))
        
        if not matches:
            messagebox.showinfo("Bilgi / Info", self.t("warn_no_num"))
            return
            
        self.matches = matches
        
        for i, match in enumerate(matches):
            val_str = match.group()
            rb = ctk.CTkRadioButton(self.radio_frame, 
                                    text=f"{self.t('found_num')} '{val_str}'", 
                                    variable=self.radio_var, 
                                    value=i,
                                    command=self.check_ready_state,
                                    font=self.font_normal,
                                    text_color=self.text_dark)
            rb.pack(anchor="w", pady=6, padx=10)
            
        if len(matches) == 1:
            self.radio_var.set(0)
            
        self.check_ready_state()
        self.status_label.configure(text=self.t("status_analyzed"), text_color=self.primary_color)

    def check_ready_state(self, *args):
        has_selection = any(var.get() for var in self.item_vars.values())
        has_radio = self.radio_var.get() != -1
        
        if has_selection and has_radio:
            self.btn_start.configure(state="normal")
        else:
            self.btn_start.configure(state="disabled")

    def start_rename(self):
        selected_items = [name for name, var in self.item_vars.items() if var.get()]
        if not selected_items:
            return
            
        template_text = self.entry_template.get().strip()
        match_idx = self.radio_var.get()
        
        if match_idx == -1 or match_idx >= len(self.matches):
            return
            
        selected_match = self.matches[match_idx]
        start_num_str = selected_match.group()
        start_num = int(start_num_str)
        padding = len(start_num_str) 
        
        prefix = template_text[:selected_match.start()]
        suffix = template_text[selected_match.end():]
        
        current_num = start_num
        success_count = 0
        total_items = len(selected_items)
        
        self.rename_history.clear()
        
        self.progress_bar.pack(pady=5)
        self.progress_bar.set(0)
        self.status_label.configure(text=self.t("status_renaming"), text_color=self.primary_color)
        
        self.btn_start.configure(state="disabled")
        self.btn_undo.configure(state="disabled")
        self.update()
        time.sleep(0.3)
        
        for i, old_name in enumerate(selected_items):
            old_path = os.path.join(self.folder_path, old_name)
            if not os.path.exists(old_path):
                continue
                
            formatted_num = str(current_num).zfill(padding)
            new_name = f"{prefix}{formatted_num}{suffix}"
            
            if os.path.isfile(old_path):
                _, ext = os.path.splitext(old_name)
                if ext and not new_name.lower().endswith(ext.lower()):
                    new_name += ext
            
            new_path = os.path.join(self.folder_path, new_name)
            
            while os.path.exists(new_path) and old_path != new_path:
                current_num += 1
                formatted_num = str(current_num).zfill(padding)
                new_name = f"{prefix}{formatted_num}{suffix}"
                
                if os.path.isfile(old_path):
                    if ext and not new_name.lower().endswith(ext.lower()):
                        new_name += ext
                new_path = os.path.join(self.folder_path, new_name)
            
            if old_path != new_path:
                try:
                    os.rename(old_path, new_path)
                    self.rename_history.append((new_path, old_path))
                    success_count += 1
                except Exception as e:
                    print(f"Error ({old_name}): {e}")
            
            current_num += 1
            
            time.sleep(0.04) 
            progress_ratio = (i + 1) / total_items
            self.progress_bar.set(progress_ratio)
            self.status_label.configure(text=f"{self.t('renaming')} ({i+1}/{total_items}): {old_name} -> {new_name}", text_color=self.text_dark)
            self.update() 
                
        if success_count > 0:
            self.status_label.configure(text=self.t("success_rename", count=success_count), text_color="#10B981") # Green
            self.btn_undo.configure(state="normal")
            self.refresh_list()
        else:
            self.status_label.configure(text=self.t("fail_rename"), text_color="#EF4444")
            self.btn_undo.configure(state="disabled")
            
        self.check_ready_state()
        self.after(2000, lambda: self.progress_bar.pack_forget())

    def undo_rename(self):
        if not self.rename_history:
            return
            
        success_count = 0
        total_items = len(self.rename_history)
        
        self.progress_bar.pack(pady=5)
        self.progress_bar.set(0)
        self.status_label.configure(text=self.t("status_undo"), text_color="#F59E0B") # Yellow
        self.btn_undo.configure(state="disabled")
        self.update()
        time.sleep(0.3)
        
        for i, (new_path, old_path) in enumerate(reversed(self.rename_history)):
            if os.path.exists(new_path) and not os.path.exists(old_path):
                try:
                    os.rename(new_path, old_path)
                    success_count += 1
                except Exception as e:
                    print(f"Undo error ({new_path} -> {old_path}): {e}")
                    
            time.sleep(0.04)
            self.progress_bar.set((i + 1) / total_items)
            self.status_label.configure(text=f"{self.t('undoing')} ({i+1}/{total_items})...", text_color=self.text_dark)
            self.update()

        self.status_label.configure(text=self.t("success_undo", count=success_count), text_color="#10B981") # Green
        self.rename_history.clear()
        self.refresh_list()
        self.check_ready_state()
        self.after(2500, lambda: self.progress_bar.pack_forget())


if __name__ == "__main__":
    app = App()
    app.mainloop()
