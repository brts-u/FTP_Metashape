import Metashape
import os
from PySide2 import QtWidgets
from dialog import *

# ==================== Metashape ====================

application: Metashape.Application = Metashape.app

def find_files(folder, types):
    return [entry.path for entry in os.scandir(folder) if
            (entry.is_file() and os.path.splitext(entry.name)[1].lower() in types)]

DEFAULT_CRS = Metashape.CoordinateSystem("EPSG:2180")
WGS84 = Metashape.CoordinateSystem("EPSG:4326")

def loadtxt(filename):
    rows = []
    with open(filename, "r") as f:
        for line in f:
            stripped = line.strip()
            if not stripped:      # skip empty lines
                continue
            parts = stripped.split()   # space-delimited
            row = [float(x) for x in parts]
            rows.append(row)
    return rows

def run_auto_processing(destination_crs, photos_directory, osnowa_crs, osnowa_path):
    document = application.document
    document.remove(document.chunks)
    chunk = document.addChunk()

    # Wybór układu docelowego
    chunk.crs = destination_crs

    # Import zdjęć
    if photos_directory == "":
        return

    photos_to_load = find_files(photos_directory, [".jpg", ".jpeg", ".tif", ".tiff"])
    chunk.addPhotos(photos_to_load)

    # Transformacja zdjęć do układu docelowego
    for camera in chunk.cameras:
        location_wgs84 = camera.reference.location
        location_destination_crs = Metashape.CoordinateSystem.transform(
            location_wgs84, WGS84, destination_crs
        )
        camera.reference.location = location_destination_crs

    osnowa = loadtxt(osnowa_path)

    for marker_data in osnowa:
        marker = chunk.addMarker()
        marker.label = str(marker_data[0])
        y, x, z = marker_data[1:]

        if osnowa_crs != destination_crs:
            x, y, z = Metashape.CoordinateSystem.transform(
                Metashape.Vector((x, y, z)), osnowa_crs, destination_crs
            )

        marker.reference.location = (x, y, z)

    chunk.crs = destination_crs
    chunk.matchPhotos(keypoint_limit = 40000, tiepoint_limit = 10000, generic_preselection = True, reference_preselection = True)
    chunk.alignCameras()

# ==================== UI Dialog ====================

class MyWidget(QDialog):
    def __init__(self, parent):
        super().__init__(parent=parent)

        self.destination_crs = DEFAULT_CRS
        self.osnowa_crs = DEFAULT_CRS
        self.osnowa_path = ""
        self.photos_directory = ""

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.on_wybierz_folder_clicked)
        self.ui.pushButton_2.clicked.connect(self.on_wybierz_csv_clicked)
        self.ui.pushButton_3.clicked.connect(self.on_wybierz_crs_osnowy_clicked)
        self.ui.pushButton_4.clicked.connect(self.on_wybierz_crs_docelowy_clicked)
        self.ui.pushButton_5.clicked.connect(self.on_uruchom_program_clicked)

    def on_uruchom_program_clicked(self):
        self.close()
        run_auto_processing(
            destination_crs=self.destination_crs,
            photos_directory=self.photos_directory,
            osnowa_crs=self.osnowa_crs,
            osnowa_path=self.osnowa_path)


    def on_wybierz_folder_clicked(self):
        folder = QFileDialog.getExistingDirectory(None, "Wybierz folder ze zdjęciami")
        self.photos_directory = folder
        dir, folder = split_directory_path(folder)
        self.ui.lineEdit.setText(folder)

    def on_wybierz_csv_clicked(self):
        csv = QFileDialog.getOpenFileName(None, "Wybierz plik CSV/TXT z osnową", "", "CSV Files (*.csv);;Text Files (*.txt);;All Files (*)")
        self.osnowa_path = csv[0]
        dir, name, ext = split_file_path(csv[0])
        self.ui.lineEdit_2.setText(name)

    def on_wybierz_crs_osnowy_clicked(self):
        self.osnowa_crs = application.getCoordinateSystem('Wybierz układ osnowy', DEFAULT_CRS)
        self.ui.lineEdit_3.setText(self.osnowa_crs.name)


    def on_wybierz_crs_docelowy_clicked(self):
        self.destination_crs = application.getCoordinateSystem('Wybierz układ docelowy', DEFAULT_CRS)
        self.ui.lineEdit_4.setText(self.destination_crs.name)

def test_dialog():
    app = QtWidgets.QApplication.instance()
    parent = app.activeWindow()
    widget = MyWidget(parent)
    widget.show()

# ==================== Podłączenie do Menu ====================

application.removeMenuItem("FTP") # NIC NIE ROBI?????
application.addMenuItem("FTP/Automatyczna orientacja", test_dialog)
