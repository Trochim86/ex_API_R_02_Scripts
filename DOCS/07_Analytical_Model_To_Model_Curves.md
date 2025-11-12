# Analytical Model To Model Curves

## Metadata
- **Plik źródłowy:** `Analytical+Model+To+Model+Curves`
- **Typ:** C#
- **Kategoria:** Model Analityczny
- **Numer:** 07

## Opis

Konwertuje krzywe modelu analitycznego na linie modelowe, umożliwiając wizualizację elementów analitycznych w przestrzeni 3D.

## Główne komponenty i funkcje

### Metody

- `AnalyticalModelToLines()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `AnalyticalModel`
- `Curve`
- `Document`
- `Element`
- `Family`
- `FamilyInstance`
- `FilteredElementCollector`
- `Line`
- `Transaction`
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

1. Konwersja modelu analitycznego na geometrię widoczną
2. Weryfikacja poprawności modelu analitycznego
3. Export danych analitycznych do dokumentacji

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

### Kolekcjonowanie elementów
Wykorzystuje `FilteredElementCollector` do efektywnego wyszukiwania elementów:
- Filtrowanie po klasie (`OfClass`)
- Filtrowanie po kategorii (`OfCategory`)
- Użycie LINQ do dalszego przetwarzania wyników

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

⚠ **Transakcje muszą być zakończone** - niezakończone transakcje mogą zablokować dokument
⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit

## Kod źródłowy

```csharp
public void AnalyticalModelToLines()
        {
            Document doc = this.ActiveUIDocument.Document;
            using (Transaction t = new Transaction(doc, "Lines for Analytical Model"))
            {
                t.Start();
                foreach (Element e in new FilteredElementCollector(doc).OfClass(typeof(FamilyInstance)))
                {
                    AnalyticalModel am = e.GetAnalyticalModel();
                    if (am == null)
                        continue;
                    foreach (Curve curve in am.GetCurves(AnalyticalCurveType.ActiveCurves))
                    {
                        if (curve is Line)
                        {
                            MakeLine(doc, curve.get_EndPoint(0), curve.get_EndPoint(1));
                        }
                    }
                }
                t.Commit();
            }
        }
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
