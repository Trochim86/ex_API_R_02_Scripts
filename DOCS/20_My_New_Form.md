# My New Form

## Metadata
- **Plik źródłowy:** `My+New+Form`
- **Typ:** C#
- **Kategoria:** Windows Forms
- **Numer:** 20

## Opis

Implementacja Windows Forms do zbierania danych od użytkownika z kontrolkami radio i text input.

## Główne komponenty i funkcje

### Metody

- `btnOK_Click()` - metoda do wykonania operacji
- `btnCancel_Click()` - metoda do wykonania operacji
- `isHoriztonal()` - metoda do wykonania operacji
- `getDistance()` - metoda do wykonania operacji

### Klasy

- `myNewForm` - klasa implementująca funkcjonalność

## Użyte klasy i interfejsy

### Klasy Revit API
Brak wykrytych klas Revit API.

### Klasy własne
- `myNewForm`

### Implementowane interfejsy
Brak zaimplementowanych interfejsów.

## Namespaces

```csharp
System
System.Collections.Generic
System.ComponentModel
System.Data
System.Drawing
System.Linq
System.Text
System.Threading.Tasks
System.Windows.Forms
```

## Parametry i wartości zwracane

Brak formalnych parametrów wejściowych/wyjściowych.

## Przypadki użycia

1. Zbieranie danych od użytkownika
2. Parametryzacja operacji batch
3. Interaktywne konfigurowanie narzędzi

## Szczegóły implementacji

### Interakcja z użytkownikiem
Wykorzystuje elementy UI do komunikacji:
- `TaskDialog` dla komunikatów
- `PickObject` dla selekcji elementów
- Formularze Windows Forms dla złożonych input'ów


## Najlepsze praktyki

1. **Zarządzanie transakcjami**: Zawsze zamykaj transakcje w blokach `using`
2. **Obsługa błędów**: Używaj try-catch dla operacji mogących zakończyć się niepowodzeniem
3. **Walidacja input'u**: Sprawdzaj dane wprowadzone przez użytkownika
5. **Dokumentacja kodu**: Komentuj nieoczywiste logiki biznesowe
6. **Testowanie**: Testuj na różnych wersjach Revit i typach projektów

## Powiązane rozszerzenia i narzędzia

### Narzędzia deweloperskie
- **RevitLookup** - inspekcja elementów i ich właściwości
- **Revit Python Shell** - interaktywne testowanie API
- **pyRevit** - framework do rozwijania narzędzi w Pythonie

### Biblioteki pomocnicze
- **RevitAPI.dll** - główna biblioteka Revit API
- **RevitAPIUI.dll** - komponenty interfejsu użytkownika

## Uwagi i ostrzeżenia

⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit

## Kod źródłowy

```csharp
﻿using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace BoostYourBIMAPITraining
{
    public partial class myNewForm : Form
    {
        public myNewForm()
        {
            InitializeComponent();
        }

        private void btnOK_Click(object sender, EventArgs e)
        {
            this.DialogResult = DialogResult.OK;
            Close();
        }

        private void btnCancel_Click(object sender, EventArgs e)
        {
            Close();
        }

        public bool isHoriztonal()
        {
            if (rdoHorizontal.Checked)
                return true;
            else
                return false;
        }

        public double getDistance()
        {
            double d;
            Double.TryParse(txtDistance.Text, out d);
            return d;
        }

    }
}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
