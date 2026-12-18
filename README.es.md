# ara1990 · Picnic and Outdoor Cooking Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Menú, seguridad de la nevera portátil y cocina al aire libre — planificados antes de extender el mantel.**

## Qué hace

Dimensiona el menú del picnic por persona, calcula el hielo de la nevera, revisa los perecederos contra la regla de la zona de peligro (2 horas; 1 hora por encima de 32 °C), estima el agua potable y arma la lista de equipaje.

## Demo (determinista, sin conexión)

```bash
./bin/ara1990 demo
./bin/ara1990 picnic exemplo/picnic.json
```

```json
{
  "people": 6,
  "hours_out": 3.0,
  "ambient_c": 29.0,
  "menu_totals": [
    {
      "name": "sandwiches",
      "perishable": true,
      "total_g": 1080
    },
    {
      "name": "fruit salad",
      "perishable": true,
      "total_g": 720
    },
    {
      "name": "chips",
      "perishable": false,
      "total_g": 360
    },
    {
      "name": "cookies",
      "perishable": false,
      "total_g": 300
    }
  ],
  "food_kg": 2.46,
  "perishable_kg": 1.8,
  "ice_needed_kg": 7.2,
  "ice_have_kg": 6.0,
  "cooler_target_c": 4,
  "danger_limit_h": 2,
  "drinking_water_l": 4.5,
  "checklist": [
    "cooler pre-chilled, ice on top of food",
    "raw meat sealed and separate",
    "thermometer in the cooler (target <= 4 C)",
    "hand-washing water and soap",
    "trash bag",
    "shade for the cooler",
    "serve perishables straight from the cooler, in small batches"
  ],
  "warnings": [
    "Ice shortfall: bring about 7.2 kg of ice (you listed 6 kg) and pre-chill the cooler.",
    "Perishables may sit out 3 h, past the 2 h danger-zone limit at this temperature: keep them in the cooler until serving and discard leftovers left out beyond the limit."
  ]
}
```

![Captura de la interfaz](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1990 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1990 serve        # http://127.0.0.1:19900
./bin/ara1990 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1990","porta":19900}` |
| `GET /api/demo` | resultado de la demo determinista |
| `POST /api/picnic` | cálculo principal, cuerpo JSON como `exemplo/picnic.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos del núcleo, la validación, el determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres README.

## Privacidad

Local y privado: escucha solo en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Orientación de seguridad alimentaria, no una garantía: mantén la nevera a 4 °C o menos, la carne cruda separada y sellada, la nevera a la sombra y desecha los perecederos fuera de plazo; ante la duda, tíralos. Cocina al aire libre: revisa las reglas locales de fuego y nunca dejes una parrilla o cocina sin vigilancia. No sustituye la orientación oficial de seguridad alimentaria.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (19xx — Comida, Sabor y Orígenes).
