import sys
import os
import sqlite3
from tkinter import *
import tkinter.messagebox as mb
from tkinter import ttk, Menu
import webbrowser

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

db = sqlite3.connect("stud_manage.db")
cr = db.cursor()

cr.execute("CREATE TABLE if not exists student(id INTEGER PRIMARY KEY AUTOINCREMENT, id_s integer, name TEXT, phon integer, adress TEXT, gender integer)")
cr.execute("""CREATE TABLE if not exists curriculum
           (id INTEGER PRIMARY KEY AUTOINCREMENT,
           student_id INTEGER,
           subject TEXT,
           grade TEXT,
           FOREIGN KEY(student_id) REFERENCES student(id))""")
db.commit()

class std_naser:
    def __init__(self, root):
        self.root = root
        self.root.geometry('1350x970+1+1')
        self.root.title('نظام ادارة الطلاب في الجامعة')
        # try:
        #     self.root.iconbitmap(resource_path('school1.ico'))
        # except:
        #     mb.showwarning("تحذير", "لم يتم العثور على ملف الأيقونة")
        
        # Configure main window colors
        self.root.configure(background='#f0f8ff')
        
        # Custom colors
        self.primary_color = '#2c3e50'
        self.secondary_color = '#3498db'
        self.accent_color = '#e74c3c'
        self.light_color = '#ecf0f1'
        self.dark_color = '#2c3e50'
        
        # Font settings
        self.title_font = ('Arial', 24, 'bold')
        self.label_font = ('Arial', 12,'bold')
        self.entry_font = ('Arial', 12,'bold')
        self.button_font = ('Arial', 12, 'bold')
        
        # Title frame
        title_frame = Frame(self.root, bg=self.primary_color)
        title_frame.pack(fill=X)
        
        title = Label(title_frame, text='نظام إدارة الطلاب', bg=self.primary_color, 
                     fg='white', font=self.title_font, padx=20, pady=10)
        title.pack()
        
        self.current_db_id = None
        self.search_criteria = StringVar()
        
        # Variables
        self.id_var = StringVar()
        self.id_s_var = StringVar()
        self.name_var = StringVar()
        self.gender_var = StringVar()
        self.adress_var = StringVar()
        self.phon_var = StringVar()
        self.search_var = StringVar()
        self.id_s_delete_var = StringVar()
        
        # Main container frame
        main_container = Frame(self.root, bg=self.light_color)
        main_container.pack(fill=BOTH, expand=True, padx=10, pady=10)
        
        # Left side - Student information and controls
        left_panel = Frame(main_container, bg='white', bd=2, relief=GROOVE)
        left_panel.pack(side=RIGHT, fill=Y, padx=5, pady=5,expand=True)
        
        # Student information frame
        info_frame = LabelFrame(left_panel, text='معلومات الطالب', font=('Arial', 14, 'bold'), 
                              bg='white', fg=self.primary_color, bd=2, relief=GROOVE)
        info_frame.pack(fill=X, padx=10, pady=10, ipadx=5, ipady=5)
        
        # Create styled labels and entries
        self.create_label_entry(info_frame, 'رقم الطالب', self.id_var)
        self.create_label_entry(info_frame, 'عمر الطالب', self.id_s_var)
        self.create_label_entry(info_frame, 'اسم الطالب', self.name_var)
        self.create_label_entry(info_frame, 'رقم الهاتف', self.phon_var)
        self.create_label_entry(info_frame, 'عنوان الطالب', self.adress_var)
        
        # Gender combobox
        gender_frame = Frame(info_frame, bg='white')
        gender_frame.pack(fill=X, padx=5, pady=5)
        
        gender_label = Label(gender_frame, text='الجنس', font=self.label_font, justify='center',
                           bg='white', width=15, anchor='w')
        gender_label.pack(side=RIGHT)
        
        combo_gender = ttk.Combobox(gender_frame, textvariable=self.gender_var, justify='center',
                                   font=self.entry_font, state="readonly")
        combo_gender['values'] = ('ذكر', 'انثى')
        combo_gender.pack(side=RIGHT, fill=X, expand=True, padx=5)
        
        # Delete student frame
        delete_frame = LabelFrame(left_panel, text='حذف طالب', font=('Arial', 14, 'bold'), 
                                bg='white', fg=self.accent_color, bd=2, relief=GROOVE)
        delete_frame.pack(fill=X, padx=10, pady=10, ipadx=5, ipady=5)
        
        self.create_label_entry(delete_frame, 'حذف طالب بالرقم', self.id_s_delete_var)
        
        # Control buttons frame
        control_frame = LabelFrame(left_panel, text='لوحة التحكم', font=('Arial', 14, 'bold'), 
                                 bg='white', fg=self.primary_color, bd=2, relief=GROOVE)
        control_frame.pack(fill=X, padx=10, pady=10, ipadx=5, ipady=5)
        
        # Create styled buttons
        buttons = [
            ('اضافة طالب', self.add_student, '#2ecc71'),
            ('تحديث بيانات الطالب', self.update_student, '#3498db'),
            ('افراغ الحقول', self.clear_fields, '#f39c12'),
            ('حذف طالب بالرقم', self.delet_student_id, '#e74c3c'),
            ('بطاقة عمل الطالب', self.student_card_work, '#9b59b6'),
            ('معلومات التواصل', self.show_contact_info, '#1abc9c'),
            ('خروج', self.root.quit, '#95a5a6')
        ]
        
        for text, command, color in buttons:
            btn = Button(control_frame, text=text, font=self.button_font, bg=color, 
                        fg='white', bd=0, command=command, padx=1, pady=1)
            btn.pack(fill=X, padx=5, pady=3,anchor='w')
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=self.dark_color))
            btn.bind("<Leave>", lambda e, b=btn, c=color: b.config(bg=c))
        
        # Right side - Search and data display
        right_panel = Frame(main_container, bg='white', bd=2, relief=GROOVE)
        right_panel.pack(side=LEFT, fill=BOTH, expand=True, padx=5, pady=5)
        
        # Search frame
        search_frame = Frame(right_panel, bg=self.light_color, bd=2, relief=GROOVE)
        search_frame.pack(fill=X, padx=10, pady=10)
        
        search_label = Label(search_frame, text='بحث', font=self.button_font, 
                           bg=self.light_color)
        search_label.pack(side=RIGHT, padx=5)
        
        self.combo_search = ttk.Combobox(search_frame, textvariable=self.search_criteria, 
                                       font=self.entry_font, state="readonly")
        self.combo_search['values'] = ('الاسم', 'الرقم', 'الهاتف')
        self.combo_search.current(0)
        self.combo_search.pack(side=RIGHT, padx=5)
        
        search_entry = Entry(search_frame, textvariable=self.search_var, width=18,justify='center',
                           font=self.entry_font, bd=2)
        search_entry.place(x=439,y=1)
        
        search_btn = Button(search_frame, text='بحث', font=self.button_font, width=15,
                          bg=self.secondary_color, fg='white', command=self.search)
        search_btn.place(x=270,y=1)
        about_btn = Button(search_frame, text='من نحن', font=self.button_font, width=15,
                          bg=self.secondary_color, fg='white', command=self.about)
        about_btn.place(x=2,y=1)
        
        # Data display frame
        data_frame = Frame(right_panel, bg='white')
        data_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)
        
        # Create a frame to hold the treeview and scrollbars
        tree_frame = Frame(data_frame)
        tree_frame.pack(fill=BOTH, expand=True)
        
        # Treeview with scrollbars - using grid for better layout control
        style = ttk.Style()
        style.configure("Treeview.Heading", font=('Arial', 13, 'bold'), 
                      background=self.primary_color, foreground='blue')
        style.configure("Treeview", font=('Arial', 11), rowheight=25)
        style.map("Treeview", background=[('selected', self.secondary_color)])
        
        # Vertical scrollbar
        scroll_y = Scrollbar(tree_frame, orient=VERTICAL)
        scroll_y.grid(row=0, column=1, sticky='ns')
        
        # Horizontal scrollbar
        scroll_x = Scrollbar(tree_frame, orient=HORIZONTAL)
        scroll_x.grid(row=1, column=0, sticky='ew')
        
        # Create the Treeview
        self.student_table = ttk.Treeview(tree_frame,
                                        columns=('gender', 'adress', 'phon', 'name', 'id_s', 'id'),
                                        yscrollcommand=scroll_y.set,
                                        xscrollcommand=scroll_x.set,
                                        height=20)
        
        # Configure scrollbars
        scroll_y.config(command=self.student_table.yview)
        scroll_x.config(command=self.student_table.xview)
        
        # Grid the Treeview
        self.student_table.grid(row=0, column=0, sticky='nsew')
        
        # Configure grid weights
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        # Configure headings
        self.student_table['show'] = 'headings'
        self.student_table.heading('gender', text='جنس الطالب')
        self.student_table.heading('adress', text='عنوان الطالب')
        self.student_table.heading('phon', text='هاتف الطالب')
        self.student_table.heading('name', text='اسم الطالب')
        self.student_table.heading('id_s', text='عمر الطالب')
        self.student_table.heading('id', text='رقم الطالب')
        
        # Configure columns
        self.student_table.column('gender', width=100, anchor='center')
        self.student_table.column('adress', width=200, anchor='center')
        self.student_table.column('phon', width=150, anchor='center')
        self.student_table.column('name', width=200, anchor='center')
        self.student_table.column('id_s', width=100, anchor='center')
        self.student_table.column('id', width=100, anchor='center')
        
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_all()

    def create_label_entry(self, parent, label_text, variable):
        frame = Frame(parent, bg='white')
        frame.pack(fill=X, padx=5, pady=5)
        
        label = Label(frame, text=label_text, font=self.label_font, 
                     bg='white', width=15, anchor='w')
        label.pack(side=RIGHT)
        
        entry = Entry(frame, textvariable=variable, font=self.entry_font, bd=2,justify='center')
        entry.pack(side=RIGHT, fill=X, expand=True, padx=5)

    def add_student(self):
        student_id_id = self.id_var.get()
        student_id = self.id_s_var.get().strip()
        student_name = self.name_var.get().strip()
        phon1 = self.phon_var.get().strip()
        adress1 = self.adress_var.get().strip()
        gender1 = self.gender_var.get().strip()
        
        if not student_id or not student_name or not phon1 or not adress1 or not gender1:
            mb.showerror("Error", "يجب ملء جميع خانات الطالب")
            return
        
        try:
            student_id_id_int = int(student_id_id)
        except ValueError:
            mb.showerror("Error", "يجب ادخال رقم صحيح في خانة رقم الطالب")
            return
        
        with sqlite3.connect("stud_manage.db") as db:
            cr = db.cursor()
            cr.execute("SELECT id FROM student WHERE id = ?", (student_id_id_int,))
            if cr.fetchone():
                mb.showerror("Error", "رقم الطالب مكرر")
                return
            
            cr.execute("SELECT name FROM student WHERE name = ?", (student_name,))
            if cr.fetchone():
                if not mb.askyesno("تنبيه", "اسم الطالب مكرر"):
                    return
            
            cr.execute("INSERT INTO student(id, id_s, name, phon, adress, gender) VALUES(?, ?, ?, ?, ?, ?)", 
                      (student_id_id, student_id, student_name, phon1, adress1, gender1))
            db.commit()
        
        mb.showinfo("Success", "تمت إضافة الطالب بنجاح")
        self.fetch_all()
        self.clear_fields()

    def fetch_all(self):
        db = sqlite3.connect("stud_manage.db")
        cr = db.cursor()
        cr.execute('SELECT * FROM student')
        rows = cr.fetchall()

        if rows:
            self.student_table.delete(*self.student_table.get_children())
            for row in rows:
                reordered_row = (row[5], row[4], row[3], row[2], row[1], row[0])
                self.student_table.insert("", END, values=reordered_row)
        db.commit()

    def delet_student_id(self):
        id_delete1 = self.id_s_delete_var.get().strip()
        if not id_delete1:
            mb.showerror("Error", "يجب إدخال اسم الطالب للحذف")
            return
        
        with sqlite3.connect("stud_manage.db") as db:
            cr = db.cursor()
            cr.execute("SELECT * FROM student WHERE id= ?", (id_delete1,))
            student_id_exists = cr.fetchone()
            
            if not student_id_exists:
                mb.showinfo("Information", f"'{id_delete1}' لا يوجد في قاعدة البيانات طالب باسم")
                return
            
            confirm = mb.askyesno("تأكيد", f"هل أنت متأكد أنك تريد حذف الطالب رقم {id_delete1}؟")
            if not confirm:
                return
            
            cr.execute("DELETE FROM student WHERE id = ?", (id_delete1,))
            db.commit()
        
        mb.showinfo("Success", f"تم حذف الطالب رقم {id_delete1}")
        self.fetch_all()
        self.id_s_delete_var.set("")

    def clear_fields(self):
        self.id_var.set("")
        self.id_s_var.set("")
        self.name_var.set("")
        self.phon_var.set("")
        self.adress_var.set("")
        self.gender_var.set("")
        self.current_db_id = None

    def get_cursor(self, event):
        cursor_row = self.student_table.focus()
        contents = self.student_table.item(cursor_row)
        row1 = contents['values']
        self.id_var.set(row1[5])
        self.id_s_var.set(row1[4])
        self.name_var.set(row1[3])
        self.phon_var.set(row1[2])
        self.adress_var.set(row1[1])
        self.gender_var.set(row1[0])
        self.current_db_id = row1[5]

    def update_student(self):
        if not self.current_db_id:
            mb.showerror("Error", "يجب اختيار طالب للتحديث أولاً")
            return
        
        student_id = self.id_s_var.get().strip()
        student_name = self.name_var.get().strip()
        phon1 = self.phon_var.get().strip()
        adress1 = self.adress_var.get().strip()
        gender1 = self.gender_var.get().strip()
        
        if not all([student_id, student_name, phon1, adress1, gender1]):
            mb.showerror("Error", "يجب ملء جميع الحقول")
            return
        
        try:
            student_id_int = int(student_id)
        except ValueError:
            mb.showerror("Error", "يجب إدخال رقم صحيح في خانة عمر الطالب")
            return
        
        with sqlite3.connect("stud_manage.db") as db:
            cr = db.cursor()
            
            cr.execute("SELECT id FROM student WHERE id_s=? AND id!=?",
                      (student_id_int, self.current_db_id))
            if cr.fetchone():
                mb.showerror("Error", "رقم الطالب مسجل مسبقاً")
                return
                
            cr.execute("""
                UPDATE student 
                SET id_s=?, name=?, phon=?, adress=?, gender=? 
                WHERE id=?
            """, (student_id_int, student_name, phon1, adress1, gender1, self.current_db_id))
            db.commit()
            
        mb.showinfo("Success", "تم تحديث بيانات الطالب بنجاح")
        self.fetch_all()
        self.clear_fields()
        self.current_db_id = None

    def search(self):
        criteria = self.search_criteria.get()
        term = self.search_var.get().strip()
        
        if not term:
            self.fetch_all()
            return
            
        try:
            with sqlite3.connect("stud_manage.db") as db:
                cr = db.cursor()
                
                if criteria == 'الاسم':
                    query = "SELECT * FROM student WHERE name LIKE ? ORDER BY name"
                    term = f'%{term}%'
                elif criteria == 'الرقم':
                    if not term.isdigit():
                        mb.showerror("خطأ", "يجب إدخال رقم صحيح للبحث")
                        return
                    query = "SELECT * FROM student WHERE id = ? ORDER BY name"
                    term = int(term)
                elif criteria == 'الهاتف':
                    query = "SELECT * FROM student WHERE phone LIKE ? ORDER BY name"
                    term = f'%{term}%'
                else:
                    self.fetch_all()
                    return
                    
                cr.execute(query, (term,))
                rows = cr.fetchall()
                
                self.student_table.delete(*self.student_table.get_children())
                
                for row in rows:
                    reordered_row = (row[5], row[4], row[3], row[2], row[1], row[0])
                    self.student_table.insert("", END, values=reordered_row)
                    
                if not rows:
                    mb.showinfo("نتيجة البحث", "لا توجد نتائج مطابقة")
        except sqlite3.Error as e:
            mb.showerror("خطأ في قاعدة البيانات", str(e))

    def about(self):
        mb.showinfo("Welcome", "Engineer Mohamad AF Nasser")

    def show_contact_info(self):
        # إنشاء نافذة منبثقة جديدة
        contact_window = Toplevel(self.root)
        contact_window.title("معلومات التواصل")
        contact_window.geometry("850x600+500+200")
        contact_window.configure(background='#f0f8ff')
        contact_window.resizable(False, False)
        
        # إطار المحتوى
        content_frame = Frame(contact_window, bg='white', bd=2, relief=GROOVE)
        content_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)
        
        # عنوان النافذة
        Label(content_frame, text="معلومات التواصل", font=('Arial', 16, 'bold'),
              bg='white', fg=self.primary_color).pack(pady=10)
        
        # معلومات التواصل
        contact_data = [
            ("رقم الهاتف", "009630936390661"),
            ("البريد الإلكتروني", "mohamadnasser0022@gmail.com"),
            ("واتساب", "009630936390661"),("GitHub", "https://github.com/memonasser1234/Student_Management_System_Python_Desktop_Application"),
        ("LinkedIn", "https://www.linkedin.com/in/mohamad-nasser-a93155358"),
        ("Portfolio", "https://sites.google.com/view/mouhamad-nasser"),
        ("FaceBook", "https://www.facebook.com/mohamad.knight.50?locale=ar_AR")
        
        ]
        
        for label, value in contact_data:
            frame = Frame(content_frame, bg='white')
            frame.pack(fill=X, padx=20, pady=5)
            
            Label(frame, text=label, font=('Arial', 12, 'bold'),
                  bg='white', width=15, anchor='e').pack(side=RIGHT)
            
            if label == "واتساب":
               Button(
               frame, text=value, font=('Arial', 12),
               bg='#25D366', fg='white',
               command=lambda: webbrowser.open("https://wa.me/9630936390661")
               ).pack(side=RIGHT, padx=5)

            elif label in ("GitHub", "LinkedIn", "Portfolio","FaceBook"):
               Button(
               frame, text=label, font=('Arial', 12, 'underline'),
               bg='white', fg='blue', bd=0, cursor='hand2',
               command=lambda url=value: webbrowser.open(url)
               ).pack(side=RIGHT, padx=5)

            else:
              Label(
              frame, text=value, font=('Arial', 12),
              bg='white'
              ).pack(side=RIGHT, padx=5)

        # زر الإغلاق
        Button(content_frame, text="إغلاق", font=self.button_font,
               bg=self.accent_color, fg='white', command=contact_window.destroy).pack(pady=10)
        Label(content_frame, text="EN.Mohamad Af Naser-Syria-Lattakia", font=('Arial', 16, 'bold'),
                  bg='white', width=15, anchor='center').pack(side='bottom',fill=X,expand=True)

    def student_card_work(self):
        if not self.current_db_id:
            mb.showerror("Error", "يجب اختيار طالب أولاً")
            return
        
        card_window = Toplevel(self.root)
        card_window.title("بطاقة عمل الطالب")
        card_window.geometry("1000x700+1+1")
        card_window.configure(background='#f0f8ff')
        
        with sqlite3.connect("stud_manage.db") as db:
            cr = db.cursor()
            cr.execute("SELECT name, id FROM student WHERE id=?", (self.current_db_id,))
            student_data = cr.fetchone()
            
            cr.execute("""SELECT subject, grade FROM curriculum 
                       WHERE student_id=? ORDER BY subject""", (self.current_db_id,))
            curriculum_data = cr.fetchall()
        
        info_frame = Frame(card_window, bg='white', bd=2, relief=GROOVE)
        info_frame.pack(fill=X, padx=10, pady=10)
        
        Label(info_frame, text="معلومات الطالب", font=('Arial', 16, 'bold'), 
              bg='white', fg=self.primary_color).pack(fill=X, pady=5)
        
        details_frame = Frame(info_frame, bg='white')
        details_frame.pack(fill=X, padx=5, pady=5)
        
        Label(details_frame, text=f"  {student_data[0]}   اسم الطالب  ", font=('Arial', 14), fg='blue',
              bg='white').pack(anchor='center', pady=5)
        
        Label(details_frame, text=f"  {student_data[1]}   رقم الطالب", font=('Arial', 14), fg="blue",
              bg='white').pack(anchor='center', pady=5)
        
        curriculum_frame = Frame(card_window, bg='white', bd=2, relief=GROOVE)
        curriculum_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)
        
        Label(curriculum_frame, text="المواد الدراسية والدرجات", 
              font=('Arial', 16, 'bold'), bg='white', fg=self.primary_color).pack(pady=10)
   
        style = ttk.Style()
        style.configure("Treeview.Heading", font=('Arial', 12, 'bold'), background=self.primary_color, foreground='blue')
        
        scroll_y = Scrollbar(curriculum_frame, orient=VERTICAL)
        scroll_x = Scrollbar(curriculum_frame, orient=HORIZONTAL)
        
        curriculum_tree = ttk.Treeview(curriculum_frame, 
                                     columns=("subject", "grade"),
                                     yscrollcommand=scroll_y.set,
                                     xscrollcommand=scroll_x.set)
        
        scroll_y.config(command=curriculum_tree.yview)
        scroll_x.config(command=curriculum_tree.xview)
        
        curriculum_tree.heading("subject", text="المادة")
        curriculum_tree.heading("grade", text="الدرجة")
        
        curriculum_tree.column("grade", width=100, anchor='center')
        curriculum_tree.column("subject", width=300, anchor='center')
        
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.pack(side=BOTTOM, fill=X)
        curriculum_tree.pack(fill=BOTH, expand=True)
        
        for grade, subject in curriculum_data:
           curriculum_tree.insert("", END, values=(subject, grade))
        
        edit_frame = Frame(card_window, bg='white', bd=2, relief=GROOVE)
        edit_frame.pack(fill=X, padx=10, pady=10)
        
        Label(edit_frame, text="إضافة/تعديل المواد", font=('Arial', 14, 'bold'), 
              bg='white', fg=self.primary_color).pack(pady=5)
        
        subject_frame = Frame(edit_frame, bg='white')
        subject_frame.pack(pady=5, padx=20, fill=X)
        
        Label(subject_frame, text="المادة", font=('Arial', 12,'bold'), 
              bg='white').pack(side=RIGHT, padx=5)
        
        subject_var = StringVar()
        subject_entry = Entry(subject_frame, textvariable=subject_var, justify='center',
                             font=('Arial', 12), bd=2)
        subject_entry.pack(side=RIGHT, fill=X, expand=True)
        
        grade_frame = Frame(edit_frame, bg='white')
        grade_frame.pack(pady=5, padx=20, fill=X)
        
        Label(grade_frame, text="الدرجة", font=('Arial', 12,'bold'), 
              bg='white').pack(side=RIGHT, padx=5)
        
        grade_var = StringVar()
        grade_entry = Entry(grade_frame, textvariable=grade_var, justify='center',
                           font=('Arial', 12), bd=2)
        grade_entry.pack(side=RIGHT, fill=X, expand=True)
        
        button_frame = Frame(edit_frame, bg='white')
        button_frame.pack(pady=10, fill=X)
        
        def add_grade():
            subject = subject_var.get().strip()
            grade = grade_var.get().strip()
            
            if not subject or not grade:
                mb.showerror("خطأ", "يجب إدخال المادة والدرجة")
                return
                
            with sqlite3.connect("stud_manage.db") as db:
                cr = db.cursor()
                
                cr.execute("""SELECT grade FROM curriculum 
                           WHERE student_id=? AND subject=?""", 
                          (self.current_db_id, subject))
                existing = cr.fetchone()
                
                if existing:
                    cr.execute("""UPDATE curriculum SET grade=? 
                               WHERE student_id=? AND subject=?""", 
                              (grade, self.current_db_id, subject))
                    action = "تم تحديث"
                else:
                    cr.execute("""INSERT INTO curriculum 
                               (student_id, subject, grade) 
                               VALUES (?, ?, ?)""", 
                              (self.current_db_id, subject, grade))
                    action = "تم إضافة"
                    
                db.commit()
                
            cr.execute("""SELECT subject, grade FROM curriculum 
                       WHERE student_id=? ORDER BY subject""", (self.current_db_id,))
            new_data = cr.fetchall()
            
            curriculum_tree.delete(*curriculum_tree.get_children())
            for subj, grd in new_data:
                curriculum_tree.insert("", END, values=(subj, grd))
                
            mb.showinfo("نجاح", f"{action} المادة بنجاح")
            subject_var.set("")
            grade_var.set("")
        
        add_button = Button(button_frame, text="إضافة/تعديل", 
                           font=self.button_font, bg=self.secondary_color, fg='white',
                           command=add_grade)
        add_button.pack(side=RIGHT, padx=10, ipadx=10)
        
        def delete_grade():
            selected = curriculum_tree.selection()
            if not selected:
                mb.showerror("خطأ", "يجب اختيار مادة للحذف")
                return
                
            subject = curriculum_tree.item(selected)['values'][0]
            
            if mb.askyesno("تأكيد", f"هل أنت متأكد من حذف مادة {subject}؟"):
                with sqlite3.connect("stud_manage.db") as db:
                    cr = db.cursor()
                    cr.execute("""DELETE FROM curriculum 
                               WHERE student_id=? AND subject=?""", 
                              (self.current_db_id, subject))
                    db.commit()
                    
                curriculum_tree.delete(selected)
                mb.showinfo("نجاح", f"تم حذف مادة {subject}")
        
        delete_button = Button(button_frame, text="حذف المادة", 
                              font=self.button_font, bg=self.accent_color, fg='white',
                              command=delete_grade)
        delete_button.pack(side=LEFT, padx=10, ipadx=10)

def login_system():
    login_win = Tk()
    login_win.geometry('500x400+500+200')
    login_win.title('نظام تسجيل الدخول')
    login_win.configure(background='#d6eaf8')
    login_win.resizable(False, False)
    
    username_var = StringVar()
    password_var = StringVar()
    
    main_frame = Frame(login_win, bg='white', bd=2, relief=GROOVE)
    main_frame.place(relx=0.5, rely=0.5, anchor=CENTER, width=400, height=300)
    
    Label(main_frame, text='نظام تسجيل الدخول', font=('Arial', 18, 'bold'), 
          bg='white', fg='#2c3e50').pack(pady=20)
    
    fields = [
        ('اسم المستخدم', username_var),
        ('كلمة المرور', password_var)
    ]
    
    for i, (label, var) in enumerate(fields):
        frame = Frame(main_frame, bg='light blue')
        frame.pack(fill=X, padx=30, pady=10)
        
        lbl = Label(frame, text=label, font=('Arial', 12,'bold'), bg='white', width=15, anchor='e')
        lbl.pack(side=RIGHT)
        
        show_char = '*' if i == 1 else ''
        entry = Entry(frame, textvariable=var, font=('Arial', 12,'bold'), bd=2, show=show_char)
        entry.pack(side=RIGHT, fill=X, expand=True)
    
    def check_login():
        username = username_var.get().strip()
        password = password_var.get().strip()
        
        if username == "admin" and password == "1234":
            login_win.destroy()
            root = Tk()
            std_naser(root)
            root.mainloop()
        else:
            mb.showerror("خطأ", "بيانات الدخول غير صحيحة")
    
    login_btn = Button(main_frame, text='دخول', font=('Arial', 14, 'bold'), 
                      bg='#3498db', fg='white', bd=0, command=check_login)
    login_btn.pack(pady=20, ipadx=20)
    login_btn.bind("<Enter>", lambda e: login_btn.config(bg='#2980b9'))
    login_btn.bind("<Leave>", lambda e: login_btn.config(bg='#3498db'))
    
    login_win.mainloop()

if __name__ == "__main__":
    login_system()