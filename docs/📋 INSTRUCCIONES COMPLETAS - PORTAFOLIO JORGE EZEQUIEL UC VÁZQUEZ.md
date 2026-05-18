# 📋 INSTRUCCIONES COMPLETAS - PORTAFOLIO JORGE EZEQUIEL UC VÁZQUEZ

## 📌 CONTENIDO INCLUIDO EN ESTE PAQUETE

Este paquete contiene **TODO** lo que necesitas para replicar tu portafolio en cualquier plataforma (Claude, Webflow, WordPress, etc.):

1. **portafolio_completo_standalone.html** - Archivo HTML completo y funcional
2. **portafolio_jorge_uc.md** - Documento Markdown con todo el contenido
3. **portafolio_jorge_uc.pdf** - PDF profesional para enviar por correo
4. **INSTRUCCIONES_PORTAFOLIO.md** - Este archivo

---

## 🚀 OPCIÓN 1: USAR EN CLAUDE (RECOMENDADO)

### Paso 1: Copiar el contenido HTML
1. Abre el archivo `portafolio_completo_standalone.html`
2. Copia TODO el contenido
3. Ve a Claude y pega el código en un nuevo mensaje

### Paso 2: Pedir a Claude que lo renderice
Envía este mensaje a Claude:

```
Aquí tengo un archivo HTML completo de mi portafolio profesional. 
Por favor:
1. Renderiza este HTML para que pueda verlo
2. Si hay algo que quiera cambiar (colores, textos, diseño), 
   avísame y lo modificamos juntos
3. Proporciona el código actualizado si hacemos cambios
```

### Paso 3: Hacer cambios
Si quieres cambiar algo, simplemente dile a Claude:
- "Cambia el color principal de azul a verde"
- "Agrega mi foto real en lugar del placeholder"
- "Modifica el texto de la sección de experiencia"
- "Cambia el diseño de las tarjetas de proyectos"

Claude actualizará el código automáticamente.

---

## 🌐 OPCIÓN 2: PUBLICAR EN NETLIFY (GRATIS)

### Paso 1: Preparar el archivo
1. Descarga `portafolio_completo_standalone.html`
2. Renómbralo a `index.html`

### Paso 2: Subir a Netlify
1. Ve a https://netlify.com
2. Crea una cuenta gratuita
3. Arrastra y suelta el archivo `index.html` en Netlify
4. ¡Listo! Tu portafolio estará en vivo en una URL como `tu-nombre.netlify.app`

---

## 📝 OPCIÓN 3: USAR EN WORDPRESS

### Paso 1: Crear una página en WordPress
1. Ve a tu dashboard de WordPress
2. Crea una nueva página
3. Cambia al editor de código (Code Editor)

### Paso 2: Pegar el HTML
1. Copia todo el contenido de `portafolio_completo_standalone.html`
2. Pégalo en el editor de código
3. Publica la página

---

## 🎨 ESTRUCTURA DEL PORTAFOLIO

Tu portafolio incluye estas secciones:

### 1. NAVEGACIÓN
- Logo "JEU"
- Enlaces a: Experiencia, Proyectos, Habilidades, Contacto
- Sticky (se queda arriba al hacer scroll)

### 2. HERO SECTION
- Tu nombre y título
- Descripción profesional
- Botones: Descargar CV, Contactar
- Estadísticas: 10+ años, 13+ personas, $14M+ leads
- Foto de perfil (reemplazar placeholder)

### 3. EXPERIENCIA LABORAL
- **Bancorp** (Junio 2023 - Presente)
  - 200+ leads en Carshop
  - $14M+ en proyectos inmobiliarios
  
- **Capillas Señoriales** (Julio 2022 - Marzo 2024)
  - Posicionamiento de marca
  - Cementerios del Mar
  
- **Comonsens** (Marzo - Junio 2024)
  - Dirección de equipo de arte
  
- **Consejo de Ciencia** (2016 - Julio 2022)
  - Base en diseño gráfico

### 4. PROYECTOS DESTACADOS
- **Carshop** - 200+ leads (Rojo)
- **Blas Cancún** - Award Winner (Cyan)
- **Eme Red Hospitalaria** - 100% Vendido (Verde)
- **Light Towers** - 70% Vendido (Amarillo)
- **Cementerios del Mar** - Innovación (Índigo)

### 5. HABILIDADES
- Liderazgo
- Marketing Digital
- Diseño & Creatividad
- Herramientas

### 6. CONTACTO
- Botones de contacto
- Información de ubicación

---

## 🎯 PERSONALIZACIONES IMPORTANTES

### 1. REEMPLAZAR LA FOTO
Busca esta línea en el HTML:
```html
<img src="https://via.placeholder.com/320x384?text=Jorge+Uc" alt="Jorge Ezequiel Uc Vázquez" class="profile-img">
```

Reemplázala con:
```html
<img src="URL_DE_TU_FOTO" alt="Jorge Ezequiel Uc Vázquez" class="profile-img">
```

### 2. AGREGAR ENLACES FUNCIONALES

**Para el botón "Descargar CV":**
```javascript
window.location.href = 'https://link-a-tu-pdf.com/portafolio.pdf';
```

**Para el botón "Contactar":**
```javascript
window.location.href = 'mailto:tu-email@gmail.com';
```

**Para el botón "LinkedIn":**
```javascript
window.location.href = 'https://linkedin.com/in/jorge-ezequiel-uc-vazquez-bab496212/';
```

### 3. CAMBIAR COLORES

Busca la sección `:root` en el CSS:
```css
:root {
    --primary: #2563eb;           /* Color azul principal */
    --primary-dark: #1e40af;      /* Azul oscuro */
    --text-dark: #0f172a;         /* Texto oscuro */
    --text-light: #64748b;        /* Texto claro */
    --bg-light: #f8fafc;          /* Fondo claro */
    --bg-white: #ffffff;          /* Blanco */
    --border: #e2e8f0;            /* Bordes */
}
```

Cambia los valores hexadecimales (#2563eb, etc.) por los colores que quieras.

### 4. MODIFICAR TEXTOS

Todos los textos están en el HTML. Simplemente busca y reemplaza:
- "Jorge Ezequiel Uc Vázquez" → Tu nombre
- "Mérida, Yucatán" → Tu ubicación
- Descripciones de proyectos
- Habilidades

---

## 📊 PALETA DE COLORES ACTUAL

| Color | Código | Uso |
|-------|--------|-----|
| Azul Primario | #2563eb | Botones, enlaces, acentos |
| Azul Oscuro | #1e40af | Hover, énfasis |
| Gris Oscuro | #0f172a | Texto principal |
| Gris Claro | #64748b | Texto secundario |
| Blanco | #ffffff | Fondo de tarjetas |
| Gris Muy Claro | #f8fafc | Fondo general |

---

## 🔧 FUNCIONALIDADES INCLUIDAS

✅ **Navegación fluida** - Scroll suave a cada sección
✅ **Responsive** - Se adapta a móvil, tablet y desktop
✅ **Tarjetas interactivas** - Efecto hover en experiencia y proyectos
✅ **Botones funcionales** - Listos para conectar a tus enlaces
✅ **Diseño moderno** - Gradientes, sombras y espaciado profesional
✅ **Accesibilidad** - Texto legible, contraste adecuado

---

## 📱 VISTA RESPONSIVA

El portafolio se ve bien en:
- 📱 Móviles (320px y más)
- 📱 Tablets (768px y más)
- 💻 Desktops (1200px y más)

---

## 🎓 CONTENIDO COMPLETO DE TU PORTAFOLIO

### PERFIL PROFESIONAL
Director Creativo Senior con 10 años de experiencia liderando equipos multidisciplinarios. Especialista en posicionamiento de marca, generación de leads de alto valor y ejecución de campañas integradas que generan resultados medibles.

### LOGROS CLAVE
- Liderazgo de 13+ personas en equipos creativos y de marketing
- Generación de $14,000,000+ MXN en valor de leads
- 200+ leads calificados en sector automotriz
- Posicionamiento exitoso de múltiples marcas
- Desarrollo de productos innovadores

### EXPERIENCIA
**Bancorp** (23 meses)
- Director Creativo
- Liderazgo de 13+ personas
- Carshop: 200+ leads
- Proyectos inmobiliarios: $14M+

**Capillas Señoriales** (20 meses)
- Líder Creativo
- Reposicionamiento de marca
- Producto innovador: Cementerios del Mar

**Comonsens** (3-4 meses)
- Líder Creativo
- Dirección de equipo de arte

**Consejo de Ciencia** (6+ años)
- Diseñador Gráfico
- Líder de equipo creativo

### HABILIDADES
**Liderazgo:**
- Equipos multidisciplinarios (13+ personas)
- Gestión creativa y de marketing
- Construcción de equipos
- Toma de decisiones estratégica

**Marketing Digital:**
- Meta Ads (Facebook, Instagram)
- Google Ads y Analytics
- TikTok Ads
- Campañas integradas

**Diseño:**
- Adobe Suite (Photoshop, Illustrator, Premiere, After Effects, InDesign)
- Identidad visual y branding
- Diseño editorial

**Herramientas:**
- Asana, Monday.com
- HubSpot, GoHighLevel, Sicop
- Integraciones de redes sociales
- Miami Ad School (Planning & Estrategia)

---

## 💡 TIPS PARA MAXIMIZAR TU PORTAFOLIO

1. **Agrega tu foto real** - Es lo primero que ven los reclutadores
2. **Incluye enlaces a proyectos** - Que puedan ver tu trabajo
3. **Personaliza los colores** - Refleja tu marca personal
4. **Mantén el contenido actualizado** - Agrega nuevos proyectos regularmente
5. **Comparte el enlace** - En LinkedIn, correo, redes sociales
6. **Descarga el PDF** - Para enviar por correo cuando lo soliciten

---

## 📞 SOPORTE

Si necesitas ayuda para:
- Cambiar colores o diseño
- Agregar nuevas secciones
- Conectar formularios
- Publicar en diferentes plataformas
- Agregar animaciones

Simplemente comparte el archivo HTML con Claude o cualquier asistente de IA y explica qué quieres cambiar.

---

## 📄 ARCHIVOS INCLUIDOS

1. **portafolio_completo_standalone.html** (5.2 KB)
   - Archivo HTML completo y funcional
   - Incluye CSS y JavaScript integrados
   - Listo para usar en cualquier plataforma

2. **portafolio_jorge_uc.md** (8.5 KB)
   - Contenido en formato Markdown
   - Ideal para blogs o wikis
   - Fácil de editar

3. **portafolio_jorge_uc.pdf** (2.3 MB)
   - Versión PDF profesional
   - Para enviar por correo
   - Imprimible

4. **INSTRUCCIONES_PORTAFOLIO.md** (Este archivo)
   - Guía completa de uso
   - Personalizaciones
   - Tips y trucos

---

## ✨ ¡LISTO PARA EMPEZAR!

Ahora tienes TODO lo que necesitas para:
✅ Mostrar tu portafolio en línea
✅ Enviarlo por correo en PDF
✅ Personalizarlo según tus necesidades
✅ Impresionar a reclutadores

**¡Buena suerte en tu búsqueda de empleo, Jorge! 🚀**

---

*Portafolio Profesional - 2026*
*Creado con ❤️ para Jorge Ezequiel Uc Vázquez*
