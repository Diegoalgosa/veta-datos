from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from catalogo.models import ProductoServicio, Paquete, Partner

class Command(BaseCommand):
    help = 'Carga datos iniciales del catálogo.'

    def handle(self, *args, **kwargs):
        ProductoServicio.objects.all().delete()
        Paquete.objects.all().delete()
        Partner.objects.all().delete()

        items = [
            {
                'nombre': 'VetaLog – Gestión Inteligente de Inventarios',
                'tipo': 'Producto',
                'categoria': 'Inventarios inteligentes',
                'enfoque': 'Control de inventario, stock, entradas, salidas y alertas desde una plataforma web segura.',
                'descripcion': 'Producto modular desarrollado para centralizar el flujo de mercancías, insumos y activos. Permite registrar movimientos, controlar usuarios, generar reportes y recibir alertas de reabastecimiento.',
                'valor': 'Permite a la empresa reducir pérdidas, mejorar la trazabilidad y tomar decisiones con información actualizada.',
                'beneficios': 'Control de stock en tiempo real; Alertas automáticas de reabastecimiento; Reportes de movimientos e inventario; Control de usuarios y permisos; Exportación de información',
                'kpis': 'Reducción de errores de inventario; Tiempo de actualización de stock; Nivel de productos críticos detectados',
                'tecnologias': 'Django · Python · SQL · JavaScript',
                'entregable': 'Sistema web de inventario con base de datos, panel administrativo y reportes.',
                'nivel': 'Producto principal',
                'destacado': True
            },
            {
                'nombre': 'Migración de Excel a Plataforma Web',
                'tipo': 'Servicio',
                'categoria': 'Transformación digital',
                'enfoque': 'Conversión de archivos Excel en sistemas web centralizados, seguros y escalables.',
                'descripcion': 'Servicio especializado para empresas que dependen de hojas de cálculo. Se migran registros, fórmulas, flujos y reportes hacia una plataforma web con base de datos y validaciones.',
                'valor': 'Reduce dependencia de archivos locales, evita duplicidad de información y mejora la colaboración entre áreas.',
                'beneficios': 'Migración de información histórica; Centralización de datos; Validaciones anti-error; Acceso desde navegador; Reducción de procesos manuales',
                'kpis': 'Porcentaje de datos migrados correctamente; Reducción de archivos duplicados; Tiempo ahorrado en captura manual',
                'tecnologias': 'Django · Python · SQL · HTML/CSS/JS',
                'entregable': 'Sistema web funcional con datos migrados, estructura SQL y capacitación básica.',
                'nivel': 'Servicio de implementación',
                'destacado': True
            },
            {
                'nombre': 'Monitoreo de Fugas Financieras',
                'tipo': 'Servicio',
                'categoria': 'Auditoría técnica',
                'enfoque': 'Detección de anomalías, duplicados y pérdidas ocultas mediante análisis de datos.',
                'descripcion': 'Servicio de auditoría técnica que analiza registros históricos para identificar errores lógicos, pagos duplicados, inconsistencias financieras y posibles fugas de presupuesto.',
                'valor': 'Ayuda a proteger la integridad financiera de la empresa y mejorar la precisión de los reportes administrativos.',
                'beneficios': 'Detección de registros duplicados; Análisis de anomalías; Reporte técnico de hallazgos; Limpieza de datos; Recomendaciones de mejora',
                'kpis': 'Monto estimado de fugas detectadas; Número de anomalías identificadas; Precisión de reportes financieros',
                'tecnologias': 'Python · Pandas · SQL · Reportes PDF/Excel',
                'entregable': 'Reporte técnico con base depurada, hallazgos y recomendaciones.',
                'nivel': 'Servicio de auditoría',
                'destacado': True
            },
        ]

        for item in items:
            ProductoServicio.objects.create(**item)

        Paquete.objects.create(
            nombre='Implementación VetaLog',
            alcance='Configuración del sistema de inventario, carga inicial de productos, usuarios, permisos, alertas y reportes básicos.',
            soporte='Incluye capacitación operativa, guía de uso y soporte inicial para ajustes menores.',
            orden=1
        )
        Paquete.objects.create(
            nombre='Migración Excel a Web',
            alcance='Análisis de archivos, limpieza de información, migración de registros, estructura SQL y validaciones principales.',
            soporte='Incluye revisión de fórmulas, prueba de datos migrados y capacitación al personal responsable.',
            orden=2
        )
        Paquete.objects.create(
            nombre='Auditoría Financiera de Datos',
            alcance='Revisión de registros históricos, detección de duplicados, anomalías, inconsistencias y generación de reporte técnico.',
            soporte='Incluye explicación de hallazgos, recomendaciones y propuesta de automatización posterior.',
            orden=3
        )

        Partner.objects.create(
            nombre='NAMCMK',
            categoria='Aliado estratégico PyME',
            descripcion='Dedicada a la solución tecnológica accesible que permite a las PyMES optimizar sus procesos administrativos y adaptarse a un entorno cada vez más digital.'
        )
        Partner.objects.create(nombre='AWS', categoria='Infraestructura cloud', descripcion='Infraestructura para alojamiento, respaldo y escalabilidad.')
        Partner.objects.create(nombre='Power BI', categoria='Business Intelligence', descripcion='Visualización de KPIs, dashboards y reportes ejecutivos.')
        Partner.objects.create(nombre='Django / Python', categoria='Desarrollo web', descripcion='Ecosistema robusto para construir sistemas web seguros.')
        Partner.objects.create(nombre='PostgreSQL', categoria='Base de datos', descripcion='Motor de base de datos escalable para soluciones empresariales.')
        Partner.objects.create(nombre='Cloudflare', categoria='Seguridad web', descripcion='Seguridad, optimización y protección de tráfico web.')

        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'vetadatos@hotmail.com', 'admin12345')

        self.stdout.write(self.style.SUCCESS('Datos cargados. Admin: admin / admin12345'))
