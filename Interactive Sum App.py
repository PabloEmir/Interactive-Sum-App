import importlib
import importlib.util
import shutil
import subprocess
import sys


def preparar_dependencia():
    try:
        importlib.util.find_spec("PySide6")
        importlib.import_module("PySide6.QtWidgets")
        importlib.import_module("PySide6.QtCore")
        return True
    except (ImportError, ModuleNotFoundError, OSError, ValueError):
        pass

    print("No se encontró la dependencia necesaria: PySide6.")
    pipx_disponible = shutil.which("pipx") is not None
    pip_disponible = importlib.util.find_spec("pip") is not None

    if pip_disponible:
        pregunta = "¿Quieres instalar PySide6 con pip? [s/N]: "
    elif pipx_disponible and importlib.util.find_spec("ensurepip") is not None:
        print(
            "Se detectó pipx, pero pipx instala aplicaciones aisladas y no "
            "puede proporcionar PySide6 a este script."
        )
        pregunta = (
            "¿Quieres habilitar pip con ensurepip e instalar PySide6? [s/N]: "
        )
    elif importlib.util.find_spec("ensurepip") is not None:
        print("No se encontró pip; se puede habilitar con ensurepip.")
        pregunta = (
            "¿Quieres habilitar pip e instalar PySide6? [s/N]: "
        )
    else:
        print(
            "Instala PySide6 manualmente con "
            f'"{sys.executable}" -m pip install PySide6 y vuelve a ejecutar la app.'
        )
        if pipx_disponible:
            print("pipx no es adecuado para instalar esta dependencia de la app.")
        return False

    try:
        respuesta = input(pregunta).strip().lower()
    except (EOFError, KeyboardInterrupt):
        print("\nInstalación cancelada. Puedes instalarla manualmente con:")
        print(f'"{sys.executable}" -m pip install PySide6')
        return False

    if respuesta not in ("s", "si", "sí", "y", "yes"):
        print("Instalación omitida. Puedes instalarla manualmente con:")
        print(f'"{sys.executable}" -m pip install PySide6')
        return False

    if not pip_disponible:
        try:
            resultado = subprocess.run(
                [sys.executable, "-m", "ensurepip", "--upgrade"], check=False
            )
        except OSError as error:
            print(f"No se pudo ejecutar ensurepip: {error}")
            return False
        if resultado.returncode != 0:
            print("No se pudo habilitar pip. Instala PySide6 manualmente.")
            return False

    try:
        resultado = subprocess.run(
            [sys.executable, "-m", "pip", "install", "PySide6"], check=False
        )
    except OSError as error:
        print(f"No se pudo ejecutar pip: {error}")
        return False
    if resultado.returncode != 0:
        print(
            "No se pudo instalar PySide6. Revisa el error anterior o instálalo "
            f'manualmente con "{sys.executable}" -m pip install PySide6.'
        )
        return False

    importlib.invalidate_caches()
    try:
        importlib.import_module("PySide6.QtWidgets")
        importlib.import_module("PySide6.QtCore")
        return True
    except (ImportError, ModuleNotFoundError, OSError, ValueError) as error:
        print(f"PySide6 se instaló, pero no se pudo cargar: {error}")
        return False


if not preparar_dependencia():
    sys.exit(1)

from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                               QHBoxLayout, QLabel, QPushButton)
from PySide6.QtCore import QTimer, Qt

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Interactive Sum App")
        self.setGeometry(100, 100, 400, 200)

        self.suma = 0


        # Widget central
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)

        # Aplicar estilo Aero al widget central
        central_widget.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                            stop:0 #E1E1E1, stop:1 #D3D3D3);
                border-radius: 10px;
            }
            QLabel {
                color: #333;
                padding: 5px;
                border: 1px solid #BBB;
                border-radius: 5px;
                background-color: rgba(255, 255, 255, 150);
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                            stop:0 #F6F7FA, stop:1 #E8EBF2);
                border: 1px solid #D4D7DE;
                border-radius: 5px;
                padding: 5px 15px;
                color: #333;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                            stop:0 #E8EBF2, stop:1 #D4D7DE);
            }
            QPushButton:pressed {
                background: #D4D7DE;
            }
            QPushButton:disabled {
                background: #F0F0F0;
                border-color: #CCC;
                color: #999;
            }
        """)

        # Layout principal
        main_layout = QVBoxLayout(central_widget)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Etiqueta para mostrar la suma
        self.etiqueta_suma = QLabel(f"Numero: {self.suma}")
        self.etiqueta_suma.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.etiqueta_suma.setStyleSheet("font-size: 16pt; font-weight: bold;")
        main_layout.addWidget(self.etiqueta_suma, 0)

        # Frame para los botones (usando QWidget y QHBoxLayout)
        button_widget = QWidget()
        button_layout = QHBoxLayout(button_widget)
        button_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(button_widget, 0)


        # Botón Suma 1
        self.boton_suma_uno = QPushButton("Suma 1")
        self.boton_suma_uno.clicked.connect(self.sumar_uno)
        button_layout.addWidget(self.boton_suma_uno)

        # Botón Auto Suma
        self.boton_auto_suma = QPushButton("Auto Suma")
        self.boton_auto_suma.clicked.connect(self.iniciar_auto_suma)
        button_layout.addWidget(self.boton_auto_suma)

        # Botón Parar
        self.boton_parar = QPushButton("Parar")
        self.boton_parar.clicked.connect(self.parar_auto_suma)
        self.boton_parar.setEnabled(False) # Equivalent to state=tk.DISABLED
        button_layout.addWidget(self.boton_parar)

        # Botón Reiniciar
        self.boton_reiniciar = QPushButton("Reiniciar")
        self.boton_reiniciar.clicked.connect(self.reiniciar_suma)
        button_layout.addWidget(self.boton_reiniciar)

        # Botón Boom
        self.boton_boom = QPushButton("Boom")
        self.boton_boom.clicked.connect(self.boom_suma)
        button_layout.addWidget(self.boton_boom)

        # Temporizador para auto suma
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.auto_sumar)

    def sumar_uno(self):
        self.suma += 1
        self.etiqueta_suma.setText(f"Suma: {self.suma}")

    def iniciar_auto_suma(self):
        if not self.timer.isActive():
            self.timer.start(1000) # Llama a auto_sumar cada segundo
            self.boton_auto_suma.setEnabled(False)
            self.boton_parar.setEnabled(True)
            self.boton_boom.setEnabled(False)

    def auto_sumar(self):
        self.sumar_uno()

    def parar_auto_suma(self):
        if self.timer.isActive():
            self.timer.stop()
            self.boton_auto_suma.setEnabled(True)
            self.boton_parar.setEnabled(False)
            self.boton_boom.setEnabled(True)

    def reiniciar_suma(self):
        if self.timer.isActive():
             self.timer.stop()
        self.suma = 0
        self.etiqueta_suma.setText(f"Suma: {self.suma}")
        self.boton_auto_suma.setEnabled(True)
        self.boton_parar.setEnabled(False)
        self.boton_boom.setEnabled(True)

    def boom_suma(self):
        if self.timer.isActive():
            self.timer.stop()
        self.etiqueta_suma.setText("∞")
        self.boton_auto_suma.setEnabled(False)
        self.boton_parar.setEnabled(False)
        self.boton_boom.setEnabled(False)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())