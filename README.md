# Sistema de Estudiantes - Diseños

Este proyecto contiene únicamente los **modelos de datos y diseños frontend** para un sistema de gestión estudiantil.

## Estructura del Proyecto

### 📁 Modelos (`miapp/models.py`)
- **Sexo**: Modelo para categorías de sexo
- **Carrera**: Modelo para carreras académicas
- **Estudiante**: Modelo principal con relación OneToOne a User de Django

### 🎨 Diseños

#### Templates (`miapp/templates/miapp/`)
- `base.html` - Template base
- `login.html` - Diseño de página de login
- `registro.html` - Diseño de página de registro
- `dashboard.html` - Diseño de dashboard estudiantil

#### CSS (`miapp/static/miapp/css/`)
- `style.css` - Estilos para login y registro
- `dashboard.css` - Estilos para dashboard

### 🎯 Características de Diseño

- ✅ Diseño moderno con gradientes
- ✅ Layout de dos columnas (formulario + info)
- ✅ Diseño responsivo
- ✅ Iconos SVG personalizados
- ✅ Formularios estilizados
- ✅ Dashboard con cards informativos

## Nota Importante

⚠️ **Este proyecto contiene SOLO diseños estáticos y modelos de datos**

- No incluye lógica de negocio
- No incluye vistas funcionales
- No incluye autenticación
- Los templates muestran datos de ejemplo

## Uso

Para ver los diseños, necesitarás implementar tus propias vistas y lógica de negocio.

### Archivos a implementar:
- `miapp/views.py` - Vistas personalizadas
- `miapp/urls.py` - URLs personalizadas
- Lógica de autenticación y registro
