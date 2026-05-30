# Kalkulator — Web App

En enkel, men komplett kalkulator-webapp bygget med **Flask** og ren **HTML/CSS/JavaScript**.

## Funksjoner

- **Grunnleggende:** addisjon, subtraksjon, multiplikasjon, divisjon
- **Avansert:** potens (`x^y`), kvadratrot (`√`), prosent (`%`)
- **API:** REST-endepunkt (`POST /calculate`) for eksterne klienter
- **UI:** Interaktivt kalkulatorgrensesnitt med tastaturstøtte
- **Feilhåndtering:** Divisjon med null, sqrt av negativt tall, ugyldig input
- **Tester:** 73 pytest-tester med full edge-case-dekning

## Kom i gang

```bash
pip install -r requirements.txt
python app.py
```

Åpne `http://localhost:5000` i nettleseren.

## Bruk

Klikk på knappene eller bruk tastaturet:
- `0-9` for sifre, `.` for desimalpunkt
- `+`, `-`, `*`, `/` for operatorer
- `Enter` / `=` for å evaluere
- `Backspace` for å slette siste siffer
- `Escape` / `C` for å nullstille

## API

`POST /calculate` med JSON-body:

```json
{"operation": "add", "a": 5, "b": 3}
```

**Operasjoner:** `add`, `subtract`, `multiply`, `divide`, `power`, `sqrt`, `percentage`

**Respons (200):**
```json
{"result": 8}
```

**Respons (400 — feil):**
```json
{"error": "Kan ikke dele på null"}
```

## Tester

```bash
pytest tests/ -v    # 73 tester
```

## Lisens

MIT
