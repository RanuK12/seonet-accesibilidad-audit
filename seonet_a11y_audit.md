# Auditoría de Accesibilidad — Seonet (seonet.com.ar)

**Fecha:** 2026-12-07
**Sitio auditado:** https://www.seonet.com.ar (homepage, HTML descargado en `seonet_home.html`)
**Estado del sitio:** Online, HTTP 200
**Rama:** `ranukita/seonet-audit`

---

## Resumen ejecutivo

Se analizó el código fuente real de la homepage de Seonet para detectar barreras de accesibilidad (WCAG 2.1). El sitio tiene una base aceptable (idioma declarado, viewport, título, imágenes con `alt`, skip link), pero presenta **barreras críticas** que impiden la navegación completa a usuarios de lectores de pantalla y teclado: ausencia de puntos de referencia ARIA (`landmark`), falta de `label` asociado a campos de formulario, uso de `aria-expanded` sin `aria-controls` consistente, y omisión de `skip to content` visible al recibir el foco.

---

## Hallazgos detectados (evidencia real del HTML)

| # | Criterio WCAG | Hallazgo | Evidencia en `seonet_home.html` | Severidad |
|---|---------------|----------|---------------------------------|-----------|
| 1 | 1.3.1 Info y Relaciones | No hay elementos landmark (`<main>`, `<nav>`, `<header>`, `<footer>`, `role="region"`, etc.) | Solo `<div id="main_content">` y `<header class="site-header">` sin `role` | Alta |
| 2 | 2.4.1 Bloquear saltos | No hay enlace "Saltar al contenido" visible al recibir el foco | Existe `<a href="#main_content" class="return-to-top">` pero es un botón de "volver arriba", no un skip link | Media |
| 3 | 1.3.1 / 4.1.2 | Campos de formulario sin `<label>` asociado | 0 etiquetas `<label>` encontradas en el HTML | Alta |
| 4 | 4.1.2 Nombre, Rol, Valor | Botones sin texto accesible ni `aria-label` | Varios `<a class="gp-btn ...">` con texto vacío o solo icono | Media |
| 5 | 4.1.2 | `aria-expanded` usado sin `aria-controls` consistente | 10 `aria-expanded="false"` / 2 `aria-expanded="true"` sin par de controles claro | Media |
| 6 | 2.4.6 Encabezados | Estructura de encabezados irregular | Solo `<h3>` en el cuerpo visible; 1 `<h1>` y 8 `<h2>` pero sin orden jerárquico claro | Baja |
| 7 | 2.4.4 Propósito del enlace | Enlaces con texto genérico ("clientes", "seo") sin contexto | `<img alt="clientes">`, `<img alt="seo">` usados como enlaces/iconos | Media |
| 8 | 1.4.3 Contraste | No verificable solo desde HTML (requiere inspección visual de CSS) | — | — |

---

## Aspectos que SÍ cumplen (positivo)

- `lang="es"` declarado en `<html>` ✅
- `<title>` descriptivo y único ✅
- Meta `description` presente ✅
- Meta `viewport` presente (responsive) ✅
- Todas las `<img>` tienen atributo `alt` (ninguna sin alt) ✅
- Existe un mecanismo de salto (`href="#main_content"`) ✅
- Uso de `aria-controls`, `aria-expanded`, `aria-labelledby`, `aria-label` en menú desplegable ✅

---

## Recomendaciones de corrección (ordenadas por prioridad)

1. **Agregar landmarks ARIA:** envolver el header en `<header role="banner">`, el menú en `<nav>`, el contenido principal en `<main>`, y el pie en `<footer role="contentinfo">`.
2. **Skip to content visible:** agregar un enlace `<a href="#main_content" class="skip-link">Saltar al contenido</a>` como primer elemento focusable del `<body>`, con estilos que lo muestren al recibir el foco.
3. **Labels en formularios:** asociar cada `<input>` con un `<label for="...">` o usar `aria-label` cuando no haya label visible.
4. **Nombres accesibles en botones:** asegurar que todo `<button>` y `<a class="btn">` tenga texto visible o `aria-label`.
5. **Aria-controls consistente:** cada elemento con `aria-expanded` debe tener un `aria-controls` que apunte al `id` del panel que expande/colapsa.

---

## Próximos pasos

- Revisar las páginas internas (no solo la homepage) para confirmar que los mismos problemas se repiten.
- Implementar las correcciones en el código de Seonet y re-auditar.
- Validar con un lector de pantalla real (NVDA/VoiceOver) y navegación solo por teclado.

---

*Informe generado por Ranukita — Ranuk IT Solutions. Basado en evidencia real del código fuente de https://www.seonet.com.ar descargada el 2026-12-07.*
