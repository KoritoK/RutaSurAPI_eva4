# Desarrollo con IA

## 1. Herramientas usadas

| Herramienta | Fecha | Para qué |
|---|---|---|
| Claude (Anthropic) | 16-12-2026 | Para revisar errores, pedir consejos de mejoras y probar posibles errores |

## 2. Qué se pidió y qué hizo la IA

| Lo que pedí | Lo que hizo la IA |
|---|---|
| Enseñar a usar mixins como en clases y no usar JWT | Hizo vistas con `GenericAPIView` y mixins para estudiar lo que pedía la pauta |
| Revisar que se cumpliera la pauta | Generó el respaldo de MySQL y quitó las credenciales del ejemplo |
| Un archivo `.bat` para que el profesor abra el proyecto más fácilmente | Creó el `.bat` que instala, prepara la base y levanta la API |
| Redactar la documentación según lo que le di | Escribió el README y los registros entregados |

## 3. Decisiones que tomé yo

- Usar mixins en lugar de repetir el código con `APIView`, para poder estudiarlo.
- No usar JWT, porque el profesor lo dijo en clases.
