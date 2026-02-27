import sys
import sqlite3
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QTableWidget, QTableWidgetItem, 
                             QLabel, QLineEdit, QPushButton, QComboBox, 
                             QMessageBox, QGroupBox, QFormLayout, QHeaderView,
                             QTabWidget, QDateEdit, QTableView)
from datetime import date

class Database:
    def __init__(self):
        self.db_name = "penjualan_pulsa.sqlite"
        self.init_db()

    def get_connection(self):
        conn = sqlite3.connect(self.db_name)
        conn.execute("PRAGMA foreign_keys = 1")
        return conn

    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Table Kasir
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS kasir (
            id_kasir INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_kasir TEXT NOT NULL
        )""")

        # Table Detail User (Pelanggan)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS detail_user (
            id_user INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_user TEXT NOT NULL,
            no_telp_user TEXT NOT NULL
        )""")

        # Table Paket
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS paket (
            id_paket INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_paket TEXT NOT NULL,
            operator TEXT NOT NULL,
            harga INTEGER NOT NULL
        )""")

        # Table Detail Transaksi
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS detail_transaksi (
            id_transaksi INTEGER PRIMARY KEY AUTOINCREMENT,
            id_kasir INTEGER,
            id_user INTEGER,
            id_paket INTEGER,
            tanggal TEXT,
            FOREIGN KEY (id_kasir) REFERENCES kasir (id_kasir) ON DELETE CASCADE,
            FOREIGN KEY (id_user) REFERENCES detail_user (id_user) ON DELETE CASCADE,
            FOREIGN KEY (id_paket) REFERENCES paket (id_paket) ON DELETE CASCADE
        )""")
        
        data_kasir = cursor.execute("SELECT * FROM kasir")
        data_user = cursor.execute("SELECT * FROM detail_user")
        data_paket = cursor.execute("SELECT * FROM paket")
        data_transaksi = cursor.execute("SELECT * FROM detail_transaksi")

        # Pengecekan jika tabel masih kosong, maka lakukan seeding data awal
        if data_kasir.fetchone() is None:
            #Seeders Data Kasir
            cursor.execute("INSERT INTO kasir (nama_kasir) VALUES ('Kasir Rijal')")
            cursor.execute("INSERT INTO kasir (nama_kasir) VALUES ('Kasir Safri')")
            cursor.execute("INSERT INTO kasir (nama_kasir) VALUES ('Kasir Dika')")
            cursor.execute("INSERT INTO kasir (nama_kasir) VALUES ('Kasir Rafif')")
            cursor.execute("INSERT INTO kasir (nama_kasir) VALUES ('Kasir Jefri')")
            cursor.execute("INSERT INTO kasir (nama_kasir) VALUES ('Kasir Yanto')")
            print("Seeding Data Kasir selesai.")
        else:
            print("Data Kasir sudah ada, tidak perlu seeding.")

        if data_user.fetchone() is None:
            # Seeders Data Detail User
            cursor.execute("INSERT INTO detail_user (nama_user, no_telp_user) VALUES ('Kaka Mahardika', '0811111111')")
            cursor.execute("INSERT INTO detail_user (nama_user, no_telp_user) VALUES ('Moh Zaki', '0822222222')")
            cursor.execute("INSERT INTO detail_user (nama_user, no_telp_user) VALUES ('Saiful Lajir', '0833333333')")
            cursor.execute("INSERT INTO detail_user (nama_user, no_telp_user) VALUES ('Sariyatno', '0844444444')")
            cursor.execute("INSERT INTO detail_user (nama_user, no_telp_user) VALUES ('Achmad Sufari', '0855555555')")
            cursor.execute("INSERT INTO detail_user (nama_user, no_telp_user) VALUES ('Yusuf Eliando', '0866666666')")
            print("Seeding Data Detail User selesai.")
        else:
            print("Data Detail User sudah ada, tidak perlu seeding.")


        if data_paket.fetchone() is None:
            # Seeders Data Paket
            cursor.execute("INSERT INTO paket (nama_paket, operator, harga) VALUES ('Hemat 5GB', 'Telkomsel', 25000)")
            cursor.execute("INSERT INTO paket (nama_paket, operator, harga) VALUES ('Freedom 10GB', 'Indosat', 35000)")
            cursor.execute("INSERT INTO paket (nama_paket, operator, harga) VALUES ('Xtra Combo 15GB', 'XL', 55000)")
            cursor.execute("INSERT INTO paket (nama_paket, operator, harga) VALUES ('Unlimited Youtube', 'Tri', 20000)")
            cursor.execute("INSERT INTO paket (nama_paket, operator, harga) VALUES ('OMG 20GB', 'Telkomsel', 75000)")
            cursor.execute("INSERT INTO paket (nama_paket, operator, harga) VALUES ('Maxstream 30GB', 'Indosat', 100000)")
            print("Seeding Data Paket selesai.")
        else:
            print("Data Paket sudah ada, tidak perlu seeding.")
        
        if data_transaksi.fetchone() is None:
            #seeders Data Transaksi
            cursor.execute("INSERT INTO detail_transaksi (id_kasir, id_user, id_paket, tanggal) VALUES (1, 1, 1, '2025-12-01')")
            cursor.execute("INSERT INTO detail_transaksi (id_kasir, id_user, id_paket, tanggal) VALUES (2, 2, 2, '2025-12-02')")
            cursor.execute("INSERT INTO detail_transaksi (id_kasir, id_user, id_paket, tanggal) VALUES (3, 3, 3, '2025-12-03')")
            cursor.execute("INSERT INTO detail_transaksi (id_kasir, id_user, id_paket, tanggal) VALUES (4, 4, 4, '2025-12-04')")
            cursor.execute("INSERT INTO detail_transaksi (id_kasir, id_user, id_paket, tanggal) VALUES (5, 5, 5, '2025-12-05')")
            cursor.execute("INSERT INTO detail_transaksi (id_kasir, id_user, id_paket, tanggal) VALUES (6, 6, 6, '2025-12-06')")
            print("Seeding Data Transaksi selesai.")
        else:
            print("Data Transaksi sudah ada, tidak perlu seeding.")

        conn.commit()
        conn.close()


    def fetch_all_transaksi(self, filter_nama="", filter_operator=""):
        conn = self.get_connection()
        cursor = conn.cursor()
        query = """
        SELECT 
            t.id_transaksi, 
            k.nama_kasir, 
            u.nama_user, 
            u.no_telp_user, 
            p.nama_paket, 
            p.operator, 
            p.harga, 
            t.tanggal,
            t.id_kasir, t.id_user, t.id_paket
        FROM detail_transaksi t
        LEFT JOIN kasir k ON t.id_kasir = k.id_kasir
        LEFT JOIN detail_user u ON t.id_user = u.id_user
        LEFT JOIN paket p ON t.id_paket = p.id_paket
        WHERE u.nama_user LIKE ? AND p.operator LIKE ?
        """
        params = (f'%{filter_nama}%', f'%{filter_operator}%')
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        return rows

    def add_transaksi(self, id_kasir, id_user, id_paket, tanggal):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO detail_transaksi (id_kasir, id_user, id_paket, tanggal) VALUES (?, ?, ?, ?)",
                       (id_kasir, id_user, id_paket, tanggal))
        conn.commit()
        conn.close()

    def update_transaksi(self, id_transaksi, id_kasir, id_user, id_paket, tanggal):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE detail_transaksi 
            SET id_kasir=?, id_user=?, id_paket=?, tanggal=? 
            WHERE id_transaksi=?
        """, (id_kasir, id_user, id_paket, tanggal, id_transaksi))
        conn.commit()
        conn.close()

    def fetch_table(self, table_name):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {table_name}")
        rows = cursor.fetchall()
        conn.close()
        return rows

    def execute_query(self, query, params=()):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(query, params)
            conn.commit()
        except sqlite3.Error as err:
            print(f"SQL Error: {err}")
        finally:
            conn.close()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setWindowTitle("Penjualan Pulsa")
        self.resize(1000, 700)
        
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        # Membuat Tab
        self.tab_transaksi = QWidget()
        self.setup_tab_transaksi()
        self.tabs.addTab(self.tab_transaksi, "Detail Transaksi")

        self.tab_paket = QWidget()
        self.setup_tab_paket()
        self.tabs.addTab(self.tab_paket, "Data Paket")

        self.tab_user = QWidget()
        self.setup_tab_user()
        self.tabs.addTab(self.tab_user, "Data Pelanggan")

        self.tab_kasir = QWidget()
        self.setup_tab_kasir()
        self.tabs.addTab(self.tab_kasir, "Data Kasir")
        
        self.tabs.currentChanged.connect(self.on_tab_change)

    def on_tab_change(self, index):
        if index == 0:
            self.load_combos_transaksi()
            self.load_data_transaksi()

    # Tab Detail Transaksi
    def setup_tab_transaksi(self):
        layout = QHBoxLayout()
        left_layout = QVBoxLayout()
        layout.addLayout(left_layout, 2)

        # Filter Transaksi
        filter_group = QGroupBox("Filter Transaksi")
        filter_layout = QHBoxLayout()
        self.t_filter_nama = QLineEdit()
        self.t_filter_nama.setPlaceholderText("Cari Nama Pelanggan...")
        self.t_filter_nama.textChanged.connect(self.load_data_transaksi)
    
        self.t_filter_operator = QLineEdit()
        self.t_filter_operator.setPlaceholderText("Cari Operator...")
        self.t_filter_operator.textChanged.connect(self.load_data_transaksi)

        filter_layout.addWidget(QLabel("Filter Pelanggan:"))
        filter_layout.addWidget(self.t_filter_nama)
        filter_layout.addWidget(QLabel("Filter Operator:"))
        filter_layout.addWidget(self.t_filter_operator)
        filter_group.setLayout(filter_layout)

        left_layout.addWidget(filter_group)

        # Table
        self.table_transaksi = QTableWidget()
        self.table_transaksi.setColumnCount(8)
        self.table_transaksi.setHorizontalHeaderLabels(["ID", "Kasir", "Pelanggan", "No. HP", "Paket", "Operator", "Harga", "Tanggal"])
        self.table_transaksi.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table_transaksi.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table_transaksi.clicked.connect(self.on_table_transaksi_click)

        left_layout.addWidget(self.table_transaksi)        

        right_layout = QVBoxLayout()
        layout.addLayout(right_layout, 1)

        # Form
        form_group = QGroupBox("Input / Edit Transaksi")
        form_layout = QFormLayout()

        self.t_input_id = QLineEdit()
        self.t_input_id.setReadOnly(True)
        self.t_input_id.setPlaceholderText("(Otomatis)")
        
        self.combo_kasir = QComboBox()
        self.combo_user = QComboBox()
        self.combo_paket = QComboBox()
        self.input_tanggal = QDateEdit()
        self.input_tanggal.setDisplayFormat("yyyy-MM-dd")
        self.input_tanggal.setDate(date.today())

        form_layout.addRow("ID Transaksi:", self.t_input_id)
        form_layout.addRow("Pilih Kasir:", self.combo_kasir)
        form_layout.addRow("Pilih Pelanggan:", self.combo_user)
        form_layout.addRow("Pilih Paket:", self.combo_paket)
        form_layout.addRow("Tanggal:", self.input_tanggal)
        form_group.setLayout(form_layout)
        right_layout.addWidget(form_group)

        # Tombol Action
        btn_layout = QVBoxLayout()
        btn_action_layout = QHBoxLayout()

        self.btn_t_add = QPushButton("Tambah Transaksi")
        self.btn_t_edit = QPushButton("Simpan Perubahan")
        self.btn_t_clear = QPushButton("Reset Form")

        btn_action_layout.addWidget(self.btn_t_add)
        btn_action_layout.addWidget(self.btn_t_edit)
        btn_action_layout.addWidget(self.btn_t_clear)
        btn_layout.addLayout(btn_action_layout)

        # Tombol Navigasi
        nav_layout = QHBoxLayout()
        self.btn_t_prev = QPushButton("< Prev")
        self.btn_t_next = QPushButton("Next >")
        nav_layout.addWidget(self.btn_t_prev)
        nav_layout.addWidget(self.btn_t_next)
        btn_layout.addLayout(nav_layout)

        right_layout.addLayout(btn_layout)
        right_layout.addStretch()

        
        
        # Signal
        self.btn_t_add.clicked.connect(self.action_add_transaksi)
        self.btn_t_edit.clicked.connect(self.action_edit_transaksi)
        self.btn_t_clear.clicked.connect(self.clear_form_transaksi)
        self.btn_t_prev.clicked.connect(self.nav_prev_transaksi)
        self.btn_t_next.clicked.connect(self.nav_next_transaksi)

        self.tab_transaksi.setLayout(layout)
        self.load_combos_transaksi()
        self.load_data_transaksi()

    def load_combos_transaksi(self):
        # Load Kasir
        self.combo_kasir.clear()
        for k in self.db.fetch_table('kasir'):
            self.combo_kasir.addItem(k[1], userData=k[0])
        
        # Load User
        self.combo_user.clear()
        for u in self.db.fetch_table('detail_user'):
            self.combo_user.addItem(f"{u[1]} ({u[2]})", userData=u[0])

        # Load Paket
        self.combo_paket.clear()
        for p in self.db.fetch_table('paket'):
            self.combo_paket.addItem(f"{p[1]} - {p[2]} (Rp{p[3]})", userData=p[0])

    def load_data_transaksi(self):
        self.curr_transaksi = self.db.fetch_all_transaksi(self.t_filter_nama.text(), self.t_filter_operator.text())
        self.table_transaksi.setRowCount(0)
        total_data = len(self.curr_transaksi)

        for i in range(total_data):
            row = self.curr_transaksi[i]
            self.table_transaksi.insertRow(i)
            for j in range(8):
                self.table_transaksi.setItem(i, j, QTableWidgetItem(str(row[j])))

    def on_table_transaksi_click(self):
        row = self.table_transaksi.currentRow()
        if row >= 0:
            data = self.curr_transaksi[row]
            self.t_input_id.setText(str(data[0]))
            self.input_tanggal.setDate(date.fromisoformat(data[7]))
            
            idx_k = self.combo_kasir.findData(data[8])
            if idx_k >= 0: self.combo_kasir.setCurrentIndex(idx_k)
            
            idx_u = self.combo_user.findData(data[9])
            if idx_u >= 0: self.combo_user.setCurrentIndex(idx_u)

            idx_p = self.combo_paket.findData(data[10])
            if idx_p >= 0: self.combo_paket.setCurrentIndex(idx_p)

    def action_add_transaksi(self):
        id_k = self.combo_kasir.currentData()
        id_u = self.combo_user.currentData()
        id_p = self.combo_paket.currentData()
        tgl = self.input_tanggal.date().toString("yyyy-MM-dd")
        
        if id_k and id_u and id_p:
            self.db.add_transaksi(id_k, id_u, id_p, tgl)
            self.load_data_transaksi()
            self.clear_form_transaksi()
            QMessageBox.information(self, "Sukses", "Transaksi berhasil!")

    def action_edit_transaksi(self):
        t_id = self.t_input_id.text()
        if not t_id: return
        id_k = self.combo_kasir.currentData()
        id_u = self.combo_user.currentData()
        id_p = self.combo_paket.currentData()
        tgl = self.input_tanggal.date().toString("yyyy-MM-dd")

        self.db.update_transaksi(t_id, id_k, id_u, id_p, tgl)
        self.load_data_transaksi()
        self.clear_form_transaksi()
        QMessageBox.information(self, "Sukses", "Transaksi diupdate!")

    def clear_form_transaksi(self):
        self.t_input_id.clear()
        self.table_transaksi.clearSelection()

    def nav_prev_transaksi(self):
        curr = self.table_transaksi.currentRow()
        if curr > 0:
            self.table_transaksi.selectRow(curr - 1)
            self.on_table_transaksi_click()

    def nav_next_transaksi(self):
        curr = self.table_transaksi.currentRow()
        if curr < self.table_transaksi.rowCount() - 1:
            self.table_transaksi.selectRow(curr + 1)
            self.on_table_transaksi_click()

    # Tab Paket
    def setup_tab_paket(self):
        layout = QHBoxLayout()

        left_layout = QVBoxLayout()
        layout.addLayout(left_layout, 2)

        # Table
        self.table_paket = QTableWidget()
        self.table_paket.setColumnCount(4)
        self.table_paket.setHorizontalHeaderLabels(["ID", "Nama Paket", "Operator", "Harga"])
        self.table_paket.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table_paket.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows) # Select per baris
        self.table_paket.clicked.connect(self.on_paket_click)
        left_layout.addWidget(self.table_paket)

        right_layout = QVBoxLayout()
        layout.addLayout(right_layout, 1)
        
        # Form
        form_group = QGroupBox("Input / Edit Paket")
        form_layout = QFormLayout()
        
        self.p_id = QLineEdit(); self.p_id.setReadOnly(True)
        self.p_id.setPlaceholderText("(Otomatis)")
        self.p_nama = QLineEdit()
        self.p_op = QLineEdit()
        self.p_harga = QLineEdit()
        
        form_layout.addRow("ID:", self.p_id)
        form_layout.addRow("Nama Paket:", self.p_nama)
        form_layout.addRow("Operator:", self.p_op)
        form_layout.addRow("Harga:", self.p_harga)
        form_group.setLayout(form_layout)
        right_layout.addWidget(form_group)

        # Tombol Action
        btn_layout = QVBoxLayout()
        btn_action_layout = QHBoxLayout()
        btn_add = QPushButton("Tambah Paket")
        btn_edit = QPushButton("Update Paket")
        btn_clear = QPushButton("Clear Form")

        btn_action_layout.addWidget(btn_add)
        btn_action_layout.addWidget(btn_edit)
        btn_action_layout.addWidget(btn_clear)
        btn_layout.addLayout(btn_action_layout)

        # Tombol Navigasi
        nav_layout = QHBoxLayout()
        self.btn_p_prev = QPushButton("< Prev")
        self.btn_p_next = QPushButton("Next >")
        nav_layout.addWidget(self.btn_p_prev)
        nav_layout.addWidget(self.btn_p_next)
        btn_layout.addLayout(nav_layout)

        right_layout.addLayout(btn_layout)
        right_layout.addStretch()

        # Signal
        btn_add.clicked.connect(self.add_paket)
        btn_edit.clicked.connect(self.edit_paket)
        btn_clear.clicked.connect(self.clear_form_paket)
        self.btn_p_prev.clicked.connect(self.nav_prev_paket)
        self.btn_p_next.clicked.connect(self.nav_next_paket)     

        self.tab_paket.setLayout(layout)
        self.load_paket()

    def nav_prev_paket(self):
        curr = self.table_paket.currentRow()
        if curr > 0:
            self.table_paket.selectRow(curr - 1)
            self.on_paket_click()

    def nav_next_paket(self):
        curr = self.table_paket.currentRow()
        if curr < self.table_paket.rowCount() - 1:
            self.table_paket.selectRow(curr + 1)
            self.on_paket_click()

    def load_paket(self):
        rows = self.db.fetch_table('paket')
        total_data = len(rows)
        self.table_paket.setRowCount(0)
        for i in range(total_data):
            row = rows[i]
            self.table_paket.insertRow(i)
            for j in range(len(row)):
                self.table_paket.setItem(i, j, QTableWidgetItem(str(row[j])))

    def on_paket_click(self):
        row = self.table_paket.currentRow()
        if row >= 0:
            self.p_id.setText(self.table_paket.item(row, 0).text())
            self.p_nama.setText(self.table_paket.item(row, 1).text())
            self.p_op.setText(self.table_paket.item(row, 2).text())
            self.p_harga.setText(self.table_paket.item(row, 3).text())

    def add_paket(self):
        self.db.execute_query("INSERT INTO paket (nama_paket, operator, harga) VALUES (?,?,?)",
                              (self.p_nama.text(), self.p_op.text(), self.p_harga.text()))
        self.load_paket()
        self.clear_form_paket()
        QMessageBox.information(self, "Info", "Paket ditambah")

    def edit_paket(self):
        if not self.p_id.text(): return
        self.db.execute_query("UPDATE paket SET nama_paket=?, operator=?, harga=? WHERE id_paket=?",
                              (self.p_nama.text(), self.p_op.text(), self.p_harga.text(), self.p_id.text()))
        self.load_paket()
        self.clear_form_paket()
        QMessageBox.information(self, "Info", "Paket diupdate")

    def clear_form_paket(self):
        self.p_id.clear()
        self.p_nama.clear()
        self.p_op.clear()
        self.p_harga.clear()

    # Tab Detail User (Pelanggan)
    def setup_tab_user(self):
        layout = QHBoxLayout()

        left_layout = QVBoxLayout()
        layout.addLayout(left_layout, 2)
        
        #Table
        self.table_user = QTableWidget()
        self.table_user.setColumnCount(3)
        self.table_user.setHorizontalHeaderLabels(["ID", "Nama User", "No. Telepon"])
        self.table_user.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table_user.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table_user.clicked.connect(self.on_user_click)
        left_layout.addWidget(self.table_user)

        right_layout = QVBoxLayout()
        layout.addLayout(right_layout, 1)
        
        form_group = QGroupBox("Input / Edit User")
        form_layout = QFormLayout()
        
        self.u_id = QLineEdit(); self.u_id.setReadOnly(True)
        self.u_id.setPlaceholderText("(Otomatis)")
        self.u_nama = QLineEdit()
        self.u_telp = QLineEdit()
        
        form_layout.addRow("ID:", self.u_id)
        form_layout.addRow("Nama User:", self.u_nama)
        form_layout.addRow("No. Telp:", self.u_telp)
        form_group.setLayout(form_layout)
        right_layout.addWidget(form_group)

        # Tombol
        btn_layout = QVBoxLayout()
        btn_action_layout = QHBoxLayout()

        btn_add = QPushButton("Tambah User")
        btn_edit = QPushButton("Update User")
        btn_clear = QPushButton("Clear Form")

        btn_action_layout.addWidget(btn_add)
        btn_action_layout.addWidget(btn_edit)
        btn_action_layout.addWidget(btn_clear)
        btn_layout.addLayout(btn_action_layout)

        # Tombol Navigasi
        nav_layout = QHBoxLayout()
        self.btn_u_prev = QPushButton("< Prev")
        self.btn_u_next = QPushButton("Next >")
        nav_layout.addWidget(self.btn_u_prev)
        nav_layout.addWidget(self.btn_u_next)
        btn_layout.addLayout(nav_layout)

        right_layout.addLayout(btn_layout)
        right_layout.addStretch()

        # Signal
        btn_add.clicked.connect(self.add_user)
        btn_edit.clicked.connect(self.edit_user)
        btn_clear.clicked.connect(self.clear_form_user)
        self.btn_u_prev.clicked.connect(self.nav_prev_user)
        self.btn_u_next.clicked.connect(self.nav_next_user)

        self.tab_user.setLayout(layout)
        self.load_user()

    def nav_prev_user(self):
        curr = self.table_user.currentRow()
        if curr > 0:
            self.table_user.selectRow(curr - 1)
            self.on_user_click()

    def nav_next_user(self):
        curr = self.table_user.currentRow()
        if curr < self.table_user.rowCount() - 1:
            self.table_user.selectRow(curr + 1)
            self.on_user_click()

    def load_user(self):
        rows = self.db.fetch_table('detail_user')
        total_data = len(rows)
        self.table_user.setRowCount(0)

        for i in range(total_data):
            row = rows[i]
            self.table_user.insertRow(i)
            for j in range(len(row)):
                self.table_user.setItem(i, j, QTableWidgetItem(str(row[j])))

    def on_user_click(self):
        row = self.table_user.currentRow()
        if row >= 0:
            self.u_id.setText(self.table_user.item(row, 0).text())
            self.u_nama.setText(self.table_user.item(row, 1).text())
            self.u_telp.setText(self.table_user.item(row, 2).text())

    def add_user(self):
        self.db.execute_query("INSERT INTO detail_user (nama_user, no_telp_user) VALUES (?,?)",
                              (self.u_nama.text(), self.u_telp.text()))
        self.load_user()
        self.clear_form_user()
        QMessageBox.information(self, "Info", "User ditambah")

    def edit_user(self):
        if not self.u_id.text(): return
        self.db.execute_query("UPDATE detail_user SET nama_user=?, no_telp_user=? WHERE id_user=?",
                              (self.u_nama.text(), self.u_telp.text(), self.u_id.text()))
        self.load_user()
        self.clear_form_user()
        QMessageBox.information(self, "Info", "User diupdate")
    
    def clear_form_user(self):
        self.u_id.clear()
        self.u_nama.clear()
        self.u_telp.clear()

    # Tab Kasir
    def setup_tab_kasir(self):
        layout = QHBoxLayout()

        left_layout = QVBoxLayout()
        layout.addLayout(left_layout, 2)
        #Table
        self.table_kasir = QTableWidget()
        self.table_kasir.setColumnCount(2)
        self.table_kasir.setHorizontalHeaderLabels(["ID", "Nama Kasir"])
        self.table_kasir.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table_kasir.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table_kasir.clicked.connect(self.on_kasir_click)
        left_layout.addWidget(self.table_kasir)
        
        right_layout = QVBoxLayout()
        layout.addLayout(right_layout, 1)
        
        form_group = QGroupBox("Input / Edit Kasir")
        form_layout = QFormLayout()
        
        self.k_id = QLineEdit(); self.k_id.setReadOnly(True)
        self.k_id.setPlaceholderText("(Otomatis)")
        self.k_nama = QLineEdit()
        
        form_layout.addRow("ID:", self.k_id)
        form_layout.addRow("Nama Kasir:", self.k_nama)
        form_group.setLayout(form_layout)
        right_layout.addWidget(form_group)

        # Tombol
        btn_layout = QVBoxLayout()
        btn_action_layout = QHBoxLayout()
        btn_add = QPushButton("Tambah Kasir")
        btn_edit = QPushButton("Update Kasir")
        btn_clear = QPushButton("Clear Form")

        btn_action_layout.addWidget(btn_add)
        btn_action_layout.addWidget(btn_edit)
        btn_action_layout.addWidget(btn_clear)
        btn_layout.addLayout(btn_action_layout)

        # Tombol Navigasi
        nav_layout = QHBoxLayout()
        self.btn_k_prev = QPushButton("< Prev")
        self.btn_k_next = QPushButton("Next >")
        nav_layout.addWidget(self.btn_k_prev)
        nav_layout.addWidget(self.btn_k_next)
        btn_layout.addLayout(nav_layout)

        # Signal
        btn_add.clicked.connect(self.add_kasir)
        btn_edit.clicked.connect(self.edit_kasir)
        btn_clear.clicked.connect(self.clear_form_kasir)
        self.btn_k_prev.clicked.connect(self.nav_prev_kasir)
        self.btn_k_next.clicked.connect(self.nav_next_kasir)

        right_layout.addLayout(btn_layout)
        right_layout.addStretch()

        self.tab_kasir.setLayout(layout)
        self.load_kasir()

    def nav_prev_kasir(self):
        curr = self.table_kasir.currentRow()
        if curr > 0:
            self.table_kasir.selectRow(curr - 1)
            self.on_kasir_click()

    def nav_next_kasir(self):
        curr = self.table_kasir.currentRow()
        if curr < self.table_kasir.rowCount() - 1:
            self.table_kasir.selectRow(curr + 1)
            self.on_kasir_click()

    def load_kasir(self):
        rows = self.db.fetch_table('kasir')
        total_data = len(rows)
        self.table_kasir.setRowCount(0)
        for i in range(total_data):
            row = rows[i]
            self.table_kasir.insertRow(i)
            for j in range(len(row)):
                self.table_kasir.setItem(i, j, QTableWidgetItem(str(row[j])))

    def on_kasir_click(self):
        row = self.table_kasir.currentRow()
        if row >= 0:
            self.k_id.setText(self.table_kasir.item(row, 0).text())
            self.k_nama.setText(self.table_kasir.item(row, 1).text())

    def add_kasir(self):
        self.db.execute_query("INSERT INTO kasir (nama_kasir) VALUES (?)", (self.k_nama.text(),))
        self.load_kasir()
        self.clear_form_kasir()
        QMessageBox.information(self, "Info", "Kasir ditambah")

    def edit_kasir(self):
        if not self.k_id.text(): return
        self.db.execute_query("UPDATE kasir SET nama_kasir=? WHERE id_kasir=?", (self.k_nama.text(), self.k_id.text()))
        self.load_kasir()
        self.clear_form_kasir()
        QMessageBox.information(self, "Info", "Kasir diupdate")

    def clear_form_kasir(self):
        self.k_id.clear()
        self.k_nama.clear()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()