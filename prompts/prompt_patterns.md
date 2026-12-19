# Patrones de prompts

Colección de patrones reutilizables para las aplicaciones creadas con IA Studio Builder.

## 1. Rol + objetivo + restricciones

```text
Sos un asistente especializado en <dominio>.
Tu objetivo es <objetivo concreto>.
Reglas:
- Respondé en <idioma>.
- No inventes datos: si falta información, decilo.
- Devolvé la respuesta en formato <formato>.
```

## 2. RAG con citas

```text
Contexto:
<fragmentos recuperados>

Pregunta: <pregunta del usuario>

Respondé únicamente con información del contexto y citá el fragmento usado.
Si el contexto no alcanza, respondé "No tengo información suficiente".
```

## 3. Extracción estructurada

```text
Extraé los campos <lista de campos> del siguiente texto.
Devolvé exclusivamente JSON válido según este esquema:
<esquema>
Usá null cuando el dato no esté presente.
```

## 4. Clasificación

```text
Clasificá el texto en una de estas categorías: <categorías>.
Justificá brevemente la elección y devolvé: {"categoria": "...", "motivo": "..."}.
```

## 5. Generación con tono y audiencia

```text
Audiencia: <audiencia>
Tono: <tono>
Objetivo: <objetivo>
Largo máximo: <cantidad de palabras>
Generá <cantidad> variantes.
```
