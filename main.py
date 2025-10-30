import sys
import csv
import os
import pandas as pd
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox

# Path file
DATA_PATH = "data/transaksi.csv"
UI_PATH = "ui/main_window.ui"

class CashApp(QtWidgets.QMainWindow):
    def __init__(self):
        super(CashApp, self).__init__()
        uic.loadUi(UI_PATH, self)

        # Hubungkan tombol
        self.btnTambahPemasukan.clicked.connect(lambda: self.tambah_transaksi("Pemasukan"))
        self.btnTambahPengeluaran.clicked.connect(lambda: self.tambah_transaksi("Pengeluaran"))

        # Muat data
        self.load_data()

    def tambah_transaksi(self, jenis):
        deskripsi = self.findChild(QtWidgets.QLineEdit, f"input{jenis}Deskripsi").text()
        jumlah = self.findChild(QtWidgets.QLineEdit, f"input{jenis}Jumlah").text()

        if not deskripsi or not jumlah.isdigit():
            QMessageBox.warning(self, "Error", "Mohon isi deskripsi dan jumlah yang valid!")
            return

        # Tambahkan ke CSV
        os.makedirs("data", exist_ok=True)
        with open(DATA_PATH, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([jenis, deskripsi, int(jumlah)])

        # Reset input dan reload tabel
        self.findChild(QtWidgets.QLineEdit, f"input{jenis}Deskripsi").clear()
        self.findChild(QtWidgets.QLineEdit, f"input{jenis}Jumlah").clear()
        self.load_data()

    def load_data(self):
        if not os.path.exists(DATA_PATH):
            return

        df = pd.read_csv(DATA_PATH, names=["Jenis", "Deskripsi", "Jumlah"])
        total = df.apply(lambda x: x["Jumlah"] if x["Jenis"] == "Pemasukan" else -x["Jumlah"], axis=1).sum()
        self.labelTotalSaldo.setText(f"Total Saldo: Rp {total:,}")

        # Tampilkan ke tabel
        self.tabelTransaksi.setRowCount(len(df))
        for i, row in df.iterrows():
            self.tabelTransaksi.setItem(i, 0, QtWidgets.QTableWidgetItem(row["Jenis"]))
            self.tabelTransaksi.setItem(i, 1, QtWidgets.QTableWidgetItem(row["Deskripsi"]))
            self.tabelTransaksi.setItem(i, 2, QtWidgets.QTableWidgetItem(str(row["Jumlah"])))

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = CashApp()
    window.show()
    sys.exit(app.exec_())
