# Origen del sistema auditado

Esta carpeta es una **instantánea** del Sistema de Ventas construido en el curso Lenguaje de Programación II (LP2).
Es el **objeto de la auditoría**: aquí sí se copia código, porque es lo que se mide, se evalúa y, en la semana 8, se refactoriza.

| Dato | Valor |
|---|---|
| Repositorio de origen | [`upeu271/271-LP2-corp-sales`](https://github.com/upeu271/271-LP2-corp-sales) |
| Rama | `semana-16` (la más avanzada: «versión final del Sistema de Ventas para la evaluación final») |
| Commit | `c74c6519153b3b6fedfe8cc887634b0c8ce86ab5` (07/12/2026) |
| Carpetas copiadas | `sales-backend/` (Spring Boot 4, Java 21, Oracle), `sales-frontend/` (Angular), `deploy/` (Docker Compose) |
| Cómo se copió | `git archive c74c651 sales-backend sales-frontend deploy` (sin historial: el historial se lee del repositorio de LP2) |

## Qué se cambió al copiar

| Cambio | Por qué |
|---|---|
| Se **quitaron** `sales-backend/src/main/resources/keys/dev-private.pem` y `dev-public.pem` | El repositorio de origen versiona una clave privada RSA (aunque sea de desarrollo). En este curso no se suben claves: [`herramientas/medicion/preparar-claves.sh`](../herramientas/medicion/preparar-claves.sh) genera un par nuevo en tu equipo y `.gitignore` lo excluye. La clave versionada en el origen es un **hallazgo** de la auditoría (semana 14). |

Nada más se modificó hasta la semana 8. Desde la semana 8, las **refactorizaciones** del caso guía cambian el código de
`sales-backend/` en la rama `semana-08` y siguientes; cada una tiene su ficha en `proyecto/` con las métricas antes y después.

## Cómo compilar, probar y medir

```bash
# Desde la raíz del repositorio. Requiere JDK 21 (y JDK 25+ solo para la herramienta CK).
herramientas/medicion/preparar-claves.sh                      # una sola vez
cd sistema-auditado/sales-backend && ./mvnw test && cd -      # 104 pruebas unitarias, sin base de datos
herramientas/medicion/medir.sh /tmp/mi-medicion               # mide y resume (unitarias)
herramientas/medicion/medir.sh /tmp/mi-medicion --integracion # + 20 pruebas de integración con un Oracle desechable (Docker)
```

Las pruebas de integración (`*IT`) necesitan Oracle: `medir.sh --integracion` levanta uno desechable en el puerto **1522**
(`herramientas/medicion/oracle-medicion.yml`), sin volumen, para no tocar el Oracle de desarrollo del puerto 1521.

## Alcance de la medición de código

Las métricas de código (semanas 7 a 9 y 14) se toman sobre **`sales-backend`** (Java). El frontend Angular entra en el tamaño
del producto (densidad de defectos de la semana 2), pero no en las métricas de mantenibilidad: es una **limitación declarada**
de la auditoría del caso guía.
