from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QFrame,
    QStackedWidget
)

from presentation.cliente.cliente_form import ClienteForm
from presentation.tipo_proyecto.tipo_proyecto_form import TipoProyectoForm
from presentation.proyecto.proyecto_form import ProyectoForm


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Sistema de Consultoría Arquitectónica")
        self.setGeometry(100, 100, 1300, 750)

        main_layout = QHBoxLayout()

        # Sidebar
        sidebar = QFrame()
        sidebar.setFixedWidth(220)
        sidebar_layout = QVBoxLayout()

        titulo_sidebar = QLabel("🏢 Studio Alpha")
        titulo_sidebar.setStyleSheet("font-size: 18px; font-weight: bold;")

        self.boton_clientes = QPushButton("Clientes")
        self.boton_tipos = QPushButton("Tipos de Proyecto")
        self.boton_proyectos = QPushButton("Proyectos")
        self.boton_salir = QPushButton("Salir")

        sidebar_layout.addWidget(titulo_sidebar)
        sidebar_layout.addSpacing(20)
        sidebar_layout.addWidget(self.boton_clientes)
        sidebar_layout.addWidget(self.boton_tipos)
        sidebar_layout.addWidget(self.boton_proyectos)
        sidebar_layout.addStretch()
        sidebar_layout.addWidget(self.boton_salir)

        sidebar.setLayout(sidebar_layout)

        # Área de contenido
        self.stacked_widget = QStackedWidget()

        self.pantalla_clientes = ClienteForm()
        self.pantalla_tipos = TipoProyectoForm()
        self.pantalla_proyectos = ProyectoForm()

        self.stacked_widget.addWidget(self.pantalla_clientes)
        self.stacked_widget.addWidget(self.pantalla_tipos)
        self.stacked_widget.addWidget(self.pantalla_proyectos)

        # Navegación
        self.boton_clientes.clicked.connect(self.mostrar_clientes)
        self.boton_tipos.clicked.connect(self.mostrar_tipos)
        self.boton_proyectos.clicked.connect(self.mostrar_proyectos)
        self.boton_salir.clicked.connect(self.close)

        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.stacked_widget)

        self.setLayout(main_layout)

        self.mostrar_clientes()

        self.setStyleSheet("""
            QWidget {
                background-color: #f5f6fa;
                font-size: 13px;
            }

            QFrame {
                background-color: white;
                border-radius: 10px;
                padding: 10px;
            }

            QPushButton {
                background-color: #4a6cf7;
                color: white;
                padding: 10px;
                border-radius: 6px;
                font-weight: bold;
                text-align: left;
            }

            QPushButton:hover {
                background-color: #3b5de0;
            }

            QLabel {
                color: #2f3640;
            }
        """)

    def mostrar_clientes(self):
        self.stacked_widget.setCurrentWidget(self.pantalla_clientes)

    def mostrar_tipos(self):
        self.stacked_widget.setCurrentWidget(self.pantalla_tipos)

    def mostrar_proyectos(self):
        self.stacked_widget.setCurrentWidget(self.pantalla_proyectos)