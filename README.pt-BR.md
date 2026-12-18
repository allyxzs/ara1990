# ara1990 · Picnic and Outdoor Cooking Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Cardápio, segurança do cooler e cozinha ao ar livre — planejados antes de estender a toalha.**

## O que faz

Dimensiona o cardápio do piquenique por pessoa, calcula o gelo do cooler, confere os perecíveis contra a regra da zona de perigo (2 horas; 1 hora acima de 32 °C), estima a água potável e monta a lista do que levar.

## Demo (determinística, offline)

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

![Print da interface](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1990 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1990 serve        # http://127.0.0.1:19900
./bin/ara1990 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês por padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1990","porta":19900}` |
| `GET /api/demo` | resultado da demo determinística |
| `POST /api/picnic` | cálculo principal, corpo JSON como `exemplo/picnic.json` |

Todos os endpoints são JSON local; nada sai da sua máquina.

## Testes

```bash
make check
```

Os testes cobrem os cálculos do núcleo, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local e privado: escuta só em 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

Orientação de segurança alimentar, não garantia: mantenha o cooler a 4 °C ou menos, carne crua separada e lacrada, cooler na sombra e descarte perecíveis fora do prazo — na dúvida, jogue fora. Cozinha ao ar livre: confira as regras locais de fogo e nunca deixe grelha ou fogareiro sem vigilância. Não substitui a orientação oficial de segurança alimentar.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (19xx — Comida, Sabor & Origens).
