# Plataforma de IA para Evaluación Predictiva de Riesgo en Pasivos Mineros

1. Introducción

+ El Perú concentra miles de pasivos ambientales mineros que representan riesgos persistentes para los ecosistemas, la salud humana y la estabilidad territorial. La magnitud del problema contrasta con la limitada capacidad operativa para intervenir simultáneamente, lo que hace indispensable contar con herramientas técnicas objetivas, trazables y escalables que permitan priorizar acciones con criterio de riesgo real.
+ La Plataforma de IA para Evaluación Predictiva de Riesgo en Pasivos Mineros propone un sistema integral de apoyo a la toma de decisiones que combina ingeniería, ciencia de datos y criterios ambientales y sociales para transformar datos dispersos en prioridades de intervención concretas.

2. Arquitectura General del Sistema
La plataforma está estructurada en cuatro capas funcionales:
- Módulo de Evaluación Técnica del Riesgo Físico-Geoquímico
- Módulo de Impacto Ambiental y Salud
- Motor de Integración, Scoring Global y Matriz de Decisión
- Capa de Visualización Estratégica en Power BI
Este diseño permite separar el rigor técnico del análisis, de la capa de decisión y comunicación estratégica.

3. Módulo de Evaluación Técnica del Riesgo
El núcleo técnico del sistema está implementado en Python y se basa en un modelo de scoring ingenieril multiparamétrico, que evalúa cada pasivo minero según variables críticas de generación y propagación de contaminación, entre ellas:
- Potencial de generación de drenaje ácido (sulfuros, PAG, PN)
- Movilidad de contaminantes (lixiviabilidad, permeabilidad, granulometría)
- Estabilidad física del depósito (factor de seguridad)
- Factores climáticos (precipitación)
- Proximidad a cuerpos de agua
- Estado actual del pasivo (abandonado, parcialmente gestionado, etc.)

Cada variable es transformada mediante funciones de scoring discretizadas (0–100) basadas en criterios técnicos, y luego integrada en un Score de Riesgo Técnico Ponderado, que permite:
- Clasificar los pasivos en cinco niveles: despreciable, bajo, moderado, alto y crítico.
- Generar un ranking técnico reproducible, objetivo y auditable.
- Estandarizar la evaluación a nivel nacional.
Este módulo constituye la base ingenieril dura del sistema.

4. Módulo de Impacto Ambiental y Salud
Sobre la base técnica se integra un segundo módulo que evalúa las consecuencias reales del riesgo, incorporando:
- Vulnerabilidad de fuentes de agua
- Afectación a suelos productivos y servicios ecosistémicos
- Bioacumulación de metales en cadenas alimentarias
- Exposición poblacional y riesgos a la salud pública
- Riesgos ocupacionales
- Sensibilidad territorial (ANP, comunidades indígenas, conflictividad social)
Este bloque se operacionaliza mediante ocho indicadores compuestos, normalizados en una escala 0–100 y consolidados en un Score Ambiental y de Salud, permitiendo pasar de una visión puramente técnica a una visión socioambiental del riesgo.

5. Motor de Integración y Matriz de Decisión
La plataforma cruza:
- El Score de Riesgo Técnico
- El Score Ambiental y de Salud
en una matriz de decisión multicuadrante, que transforma el análisis en recomendaciones operativas concretas, tales como:
- Intervención inmediata
- Remediación prioritaria
- Monitoreo activo
- Vigilancia periódica
Este motor convierte a la plataforma en un sistema de decisión, no solo en un ranking descriptivo.
El resultado final es un dataset estratégico consolidado, listo para consumo por autoridades, gestores de proyectos y tomadores de decisión.

6. Visualización y Prototipo en Power BI
El proyecto contempla un dashboard interactivo en Power BI que permite:
- Explorar el mapa de pasivos por nivel de riesgo.
- Visualizar perfiles de riesgo multidimensional por pasivo.
- Filtrar por región, cuenca, tipo de impacto o nivel de prioridad.
- Simular escenarios de priorización y planificación de intervenciones.
Esta capa convierte el modelo técnico en una herramienta usable por decisores no técnicos.

7. Rol de la Inteligencia Artificial
Aunque el sistema actual funciona con reglas expertas y modelos determinísticos, su arquitectura está preparada para evolucionar hacia:
- Modelos predictivos de deterioro del pasivo.
- Priorización dinámica con machine learning.
- Detección de patrones complejos de riesgo.
- Simulación de escenarios futuros (clima, expansión urbana, degradación progresiva).
Esto transforma la plataforma de un sistema reactivo a un sistema predictivo.

8. Enfoque de Sostenibilidad y Química Verde
La plataforma se alinea directamente con los principios de:
- Prevención de contaminación antes que remediación.
- Minimización de exposición a sustancias peligrosas.
- Protección de ecosistemas y salud humana desde el diseño de la gestión.
- Uso eficiente de recursos públicos mediante priorización basada en impacto real.
Asimismo, incorpora un enfoque de economía circular y gestión preventiva del pasivo.

9. Conclusión
La Plataforma de IA para Evaluación Predictiva de Riesgo en Pasivos Mineros constituye una herramienta estratégica de nueva generación para el Estado peruano, al integrar ingeniería, datos, ambiente y salud en un único sistema de decisión.
Su principal aporte es transformar un problema masivo y difuso en un portafolio priorizado, defendible técnicamente y socialmente justo, permitiendo que cada sol invertido en remediación maximice el daño evitado.
<img width="1600" height="890" alt="image" src="https://github.com/user-attachments/assets/3955d70e-c9c6-48e2-8c92-612230b6ce30" />
