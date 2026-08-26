import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QLineEdit, QLabel
from PyQt6.QtCore import Qt
from pyowm import OWM
from pyowm.utils.config import get_default_config

def klik():
    API_KEY = "c568370bb1f7c5bb43e43eb276cb69bd"
    config_dict = get_default_config()
    config_dict['language'] = 'pl'

    try:
        owm = OWM(API_KEY, config_dict)
        mgr = owm.weather_manager()

        miasto_pogoda= miasto.text().strip()

        observation = mgr.weather_at_place(f"{miasto_pogoda},PL")
        w = observation.weather

        temperatura = w.temperature('celsius')['temp']
        wilgotnosc = w.humidity
        opis = w.detailed_status
        cisnienie = w.pressure['press']

        tekst_pogoda = QLabel(f"""
            Pogoda dla: {miasto.text()}
           🌡️ Temperatura: {temperatura}°C
            💧 Wilgotność: {wilgotnosc}%
            🎈 Ciśnienie: {cisnienie} hpa
            🌦️ Opis: {opis}

        """)

        tekst_pogoda.setStyleSheet("""
            QLabel {
                font-size: 15px;
                font-family: arial;
            
            
            }

        """)

        uklad.addWidget(tekst_pogoda)

    except Exception as e:
        print("Wystapil blad!")

    def czysc():
        tekst_pogoda.deleteLater()
        przycisk2.deleteLater()    

    przycisk2 = QPushButton("Czyść")
    
    przycisk2.clicked.connect(czysc)
    
    uklad.addWidget(przycisk2)    


app = QApplication(sys.argv)

okno = QWidget()
okno.setWindowTitle("Pogoda 1.0 by Sławek")
okno.setFixedSize(300,300)

uklad = QVBoxLayout()

tekst2 = QLabel("Aplikacja stworzona przy użyciu: pyowm, openweathermap.org")
tekst2.setStyleSheet("""
    QLabel {
        height: 50px;
        font-size: 10px;
        font-family: arial;
    
    }

""")

tekst2.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)

tekst = QLabel("Podaj miasto:")
tekst.setStyleSheet("""
    QLabel {
        font-size: 15px;
        font-family: verdana;
    
    }

""")

tekst.setFixedHeight(20)

miasto = QLineEdit()

przycisk = QPushButton("Sprawdź pogodę")

przycisk.setStyleSheet("""
    QPushButton {
        background-color: #2b5c8f;
        color: white;
        font-size: 15px;
        font-family: Arial;
        border-radius: 8px;
        padding: 10px 20px;
        border-radius: 15px;
        font-weight: bold;

    }

    .QPushButton:hover{
        background-color:blue;
    
    }    

""")

przycisk.clicked.connect(klik)

uklad.addWidget(tekst2)
uklad.addWidget(tekst)
uklad.addWidget(miasto)
uklad.addWidget(przycisk)
okno.setLayout(uklad)

okno.show()
sys.exit(app.exec())