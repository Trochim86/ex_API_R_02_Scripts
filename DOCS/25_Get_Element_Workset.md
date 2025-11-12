# Get Element Workset

## Metadata
- **Plik źródłowy:** `Get+Element+Workset`
- **Typ:** C#
- **Kategoria:** Worksharing
- **Numer:** 25

## Opis

Odczytywanie informacji o Workset przypisanym do elementu w projektach worksharing.

## Główne komponenty i funkcje

### Metody

- `getElementWorkset()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `Document`
- `Element`
- `Line`
- `TaskDialog`
- `UIDocument`
- `Workset`
- `WorksetId`
- `WorksetTable`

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

1. Audyt przypisań elementów do worksetów
2. Zarządzanie współpracą zespołową
3. Identyfikacja właścicieli elementów

## Szczegóły implementacji

### Operacje geometryczne
Implementuje zaawansowane operacje na geometrii:
- Obliczenia wektorowe (XYZ)
- Tworzenie i manipulacja krzywymi
- Operacje na bryłach (Solid)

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
public void getElementWorkset()
		{
			UIDocument uidoc = this.ActiveUIDocument;
			Document doc = uidoc.Document;
			
			Element e = doc.GetElement(uidoc.Selection.PickObject(ObjectType.Element));
			WorksetId workId = e.WorksetId;
			WorksetTable table = doc.GetWorksetTable();
			Workset workset = table.GetWorkset(workId);
			TaskDialog.Show("Element", e.Name + Environment.NewLine + e.Id + Environment.NewLine + workset.Name + " - " + workset.Owner);
		}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
