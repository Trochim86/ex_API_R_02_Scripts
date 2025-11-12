# Finding Nearest Level Below A Z Value

## Metadata
- **Plik źródłowy:** `Finding+Nearest+Level+Below+A+Z+Value+`
- **Typ:** C#
- **Kategoria:** Zapytania i Wyszukiwanie
- **Numer:** 22

## Opis

Algorytmy wyszukiwania najbliższego poziomu poniżej danej wartości Z - implementacja tradycyjna i LINQ.

## Główne komponenty i funkcje

### Metody

- `nearestBelowWithForeach()` - metoda do wykonania operacji
- `nearestBelowWithLINQ()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `Document`
- `Element`
- `FilteredElementCollector`
- `Level`
- `TaskDialog`
- `UIDocument`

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

1. Automatyczne pozycjonowanie elementów na kondygnacjach
2. Analiza wysokościowa modelu
3. Walidacja parametrów Z elementów

## Szczegóły implementacji

### Kolekcjonowanie elementów
Wykorzystuje `FilteredElementCollector` do efektywnego wyszukiwania elementów:
- Filtrowanie po klasie (`OfClass`)
- Filtrowanie po kategorii (`OfCategory`)
- Użycie LINQ do dalszego przetwarzania wyników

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
public void nearestBelowWithForeach()
{
	Document doc = this.ActiveUIDocument.Document;
	double z = 22.5;
	Level nearestLevelBelow = null;
	foreach (Level level in new FilteredElementCollector(doc).OfClass(typeof(Level)).Cast<Level>())
	{
		// initialize a value for nearestLevelBelow for the first time through the loop
		if (nearestLevelBelow == null)
		{
			nearestLevelBelow = level;
			continue;
		}
		
		if (level.Elevation <= z && level.Elevation > nearestLevelBelow.Elevation)
			nearestLevelBelow = level;
	}
	TaskDialog.Show("Level", nearestLevelBelow.Name + ", " + nearestLevelBelow.Elevation);
}

public void nearestBelowWithLINQ()
{
	Document doc = this.ActiveUIDocument.Document;
	double z = 22.5;
	Level nearestLevelBelow = new FilteredElementCollector(doc).OfClass(typeof(Level)).Cast<Level>().Where(q => q.Elevation <= z).OrderByDescending(q => q.Elevation).First();
	TaskDialog.Show("Level", nearestLevelBelow.Name + ", " + nearestLevelBelow.Elevation);
}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
