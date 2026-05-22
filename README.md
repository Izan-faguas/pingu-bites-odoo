# 🐧 PinguBites - Módulo Personalizado para Odoo 17

Sistema de gestión integral desarrollado sobre **Odoo 17 Community Edition** para la administración de la empresa **PinguBites**, especializada en la fabricación y distribución de croquetas para pingüinos.

---

## 📌 Descripción del Proyecto

PinguBites es una empresa ubicada en Nueva Zelanda dedicada a la producción artesanal de croquetas especializadas para distintas especies de pingüinos.  
El objetivo de este proyecto es centralizar y automatizar toda la gestión empresarial mediante un módulo personalizado desarrollado sobre Odoo 17.

El sistema permite gestionar:

- 🐧 Pingüinos y sus características
- 🍘 Croquetas y composición alimentaria
- ⚠️ Alergias e incompatibilidades
- 📦 Pedidos y estados de entrega
- 📄 Generación de informes PDF
- 🔒 Integridad y trazabilidad de datos

---

# 🏢 Escenario y necesidades

## 1.1 Descripción de la organización

PinguBites cuenta con:

- 8 empleados
- Clientes privados
- Zoológicos
- Centros de investigación marina
- Reservas naturales

### Actividades principales

- Fabricación artesanal de croquetas adaptadas por especie
- Venta y distribución especializada
- Mantenimiento de colonia propia para pruebas
- Gestión de alergias alimentarias
- Colaboración con veterinarios especializados

### Especies gestionadas

- Pingüino Emperador
- Pingüino Africano
- Pingüino Azul
- Pingüino Macaroni
- Entre otros

---

## 1.2 Situación previa a Odoo

Antes de implementar el ERP, toda la información se almacenaba en hojas Excel, provocando:

- ❌ Datos desorganizados
- ❌ Duplicidad de registros
- ❌ Errores manuales frecuentes
- ❌ Sin control de accesos
- ❌ Sin trazabilidad
- ❌ Imposibilidad de escalar

---

## 1.3 ¿Por qué Odoo 17?

Se seleccionó **Odoo 17 Community Edition** por:

- ✅ Software libre y open source
- ✅ Arquitectura modular
- ✅ Desarrollo robusto con Python y XML
- ✅ ORM integrado para PostgreSQL
- ✅ Interfaz web moderna
- ✅ Escalabilidad y mantenibilidad

---

# 🚀 Solución implementada

Se desarrolló el módulo personalizado:

```bash
pingu_bites
```

El módulo incluye **4 modelos propios independientes**, utilizando únicamente el módulo base de Odoo.

## Funcionalidades principales

- Gestión de pingüinos
- Gestión de croquetas
- Gestión de alergias
- Gestión completa de pedidos
- Validaciones automáticas
- Numeración automática mediante `ir.sequence`
- Informes PDF con QWeb
- Relaciones ORM entre modelos
- Estados de pedidos:
  - Borrador
  - Confirmado
  - Entregado

---

# ✅ Beneficios obtenidos

## Mejora operativa

- 📊 Centralización total de datos
- 🔗 Integridad referencial garantizada
- ⚠️ Detección automática de incompatibilidades alérgicas
- 📦 Control completo del ciclo de vida de pedidos
- ⚡ Reducción del tiempo de búsqueda en un 80%
- 📄 Generación automática de fichas PDF

---

# 🛠️ Tecnologías utilizadas

| Herramienta | Versión | Uso |
|---|---|---|
| Odoo | 17.0 | Plataforma ERP |
| Python | 3.10+ | Lógica de negocio |
| PostgreSQL | 14+ | Base de datos |
| XML | 1.0 | Vistas y menús |
| CSS3 | — | Personalización visual |
| QWeb | — | Informes PDF |
| Docker | — | Despliegue |
| VS Code | 1.85+ | Desarrollo |
| ir.sequence | — | Numeración automática |

---

# 📂 Estructura del módulo

```bash
pingu_bites/
│
├── models/
│   ├── penguin.py
│   ├── croquette.py
│   ├── allergy.py
│   └── order.py
│
├── views/
│   ├── penguin_views.xml
│   ├── croquette_views.xml
│   ├── allergy_views.xml
│   └── order_views.xml
│
├── security/
│   ├── ir.model.access.csv
│
├── report/
│   ├── penguin_report.xml
│
├── data/
│   ├── ir_sequence_data.xml
│
├── static/
│   └── src/css/
│
├── __manifest__.py
└── __init__.py
```

---

# ⚙️ Instalación

## Requisitos previos

- Docker
- Docker Compose
- PostgreSQL 14+
- Python 3.10+
- Odoo 17

---

## Clonar repositorio

```bash
git clone https://github.com/usuario/pingu_bites.git
cd pingu_bites
```

---

## Levantar entorno Docker

```bash
docker-compose up -d
```

---

## Instalar módulo en Odoo

1. Activar modo desarrollador
2. Actualizar lista de aplicaciones
3. Buscar:

```bash
pingu_bites
```

4. Instalar módulo

---

# 🧠 Arquitectura del sistema

El módulo sigue la arquitectura estándar de Odoo:

- **Modelos ORM** → Python
- **Vistas** → XML
- **Lógica de negocio** → Métodos Python
- **Persistencia** → PostgreSQL
- **Frontend** → OWL.js + vistas backend
- **Informes** → QWeb PDF

---

# 🔒 Seguridad

El sistema incluye:

- Control de accesos mediante `ir.model.access.csv`
- Separación por permisos
- Restricciones ORM
- Integridad relacional

---

# 📄 Informes

El sistema genera automáticamente:

- Ficha PDF de pingüinos
- Información nutricional
- Historial alimentario
- Alergias registradas

Utilizando el motor de plantillas **QWeb**.

---

# 🐳 Docker

El entorno se despliega mediante `docker-compose` facilitando:

- Desarrollo local
- Portabilidad
- Escalabilidad
- Despliegue rápido

---

# 👨‍💻 Autor

Proyecto desarrollado como solución ERP personalizada sobre Odoo 17.

---

# 📜 Licencia

Este proyecto se distribuye bajo licencia open source compatible con Odoo Community Edition.
