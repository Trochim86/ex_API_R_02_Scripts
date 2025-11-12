# Set Project Units

## Metadata
- **Plik źródłowy:** `Set+Project+Units.txt`
- **Typ:** C#
- **Kategoria:** Konfiguracja Projektu
- **Numer:** 28

## Opis

Konfiguracja jednostek projektu (długość, objętość) z dokładnością i symbolami.

## Główne komponenty i funkcje

### Metody

- `setUnits()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `DisplayUnitType`
- `Document`
- `FormatOptions`
- `Transaction`
- `UnitType`
- `Units`

### Klasy własne
Brak własnych klas.

### Implementowane interfejsy
Brak zaimplementowanych interfejsów.

## Namespaces

```csharp
// Brak using statements
```

## Parametry i wartości zwracane

Brak formalnych parametrów wejściowych/wyjściowych.

## Przypadki użycia

1. Standaryzacja jednostek w szablonach
2. Konwersja projektów między systemami jednostek
3. Ustawienia domyślne dla nowych projektów

## Szczegóły implementacji

### Zarządzanie transakcjami
Skrypt używa transakcji do modyfikacji dokumentu Revit:
```csharp
using (Transaction t = new Transaction(doc, "Nazwa transakcji"))
{
    t.Start();
    // Operacje modyfikujące dokument
    t.Commit();
}
```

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

⚠ **Transakcje muszą być zakończone** - niezakończone transakcje mogą zablokować dokument
⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit

## Kod źródłowy

```csharp
public void setUnits()
{
	Document doc = this.Document;
	Units units = doc.GetUnits();
	
	FormatOptions foLength = units.GetFormatOptions(UnitType.UT_Length);
	foLength.DisplayUnits = DisplayUnitType.DUT_MILLIMETERS;
	foLength.UnitSymbol = UnitSymbolType.UST_MM;
	foLength.Accuracy = 10;
	
	FormatOptions foVolume = units.GetFormatOptions(UnitType.UT_Volume);
	foVolume.DisplayUnits = DisplayUnitType.DUT_CUBIC_METERS;
	foVolume.UnitSymbol = UnitSymbolType.UST_NONE;
	
	units.SetFormatOptions(UnitType.UT_Length, foLength);
	units.SetFormatOptions(UnitType.UT_Volume, foVolume);
	
	using(Transaction t = new Transaction(doc, "set units"))
	{
		t.Start();
		doc.SetUnits(units);
		t.Commit();
	}
	
}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
