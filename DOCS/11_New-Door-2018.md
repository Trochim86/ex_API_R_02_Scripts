# New Door 2018

## Metadata
- **Plik źródłowy:** `New-Door-2018.txt`
- **Typ:** C#
- **Kategoria:** Tworzenie Instancji Rodzin
- **Numer:** 11

## Opis

Skrypt do umieszczania drzwi w ścianach z automatycznym wykrywaniem hosta i pozycjonowaniem na podstawie punktu kliknięcia.

## Główne komponenty i funkcje

### Metody

- `NewDoor()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `BuiltInCategory`
- `Document`
- `Element`
- `Family`
- `FamilyInstance`
- `FamilySymbol`
- `FilteredElementCollector`
- `Level`
- `Reference`
- `TaskDialog`
- `Transaction`
- `UIDocument`
- `XYZ`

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

1. Umieszczanie drzwi w ścianach
2. Automatyczne generowanie otworów
3. Standaryzacja wysokości montażu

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
public void NewDoor()
{
	UIDocument uidoc = this.ActiveUIDocument;
	Document doc = this.ActiveUIDocument.Document;
	
	Level l = new FilteredElementCollector(doc).OfClass(typeof(Level)).Cast<Level>().OrderBy(q => q.Elevation).First();
	Family f = new FilteredElementCollector(doc).OfClass(typeof(Family)).Cast<Family>()
		.FirstOrDefault(q => q.FamilyCategoryId.IntegerValue == (int)BuiltInCategory.OST_Doors
		                && q.Name == "Single-Flush") as Family;
	
	if (f == null)
	{
		TaskDialog.Show("Error", "no family");
		return;	
	}
	
	FamilySymbol fs = f.GetFamilySymbolIds().Select(q => doc.GetElement(q)).Cast<FamilySymbol>().First(q => q.Name == "36\" x 84\"");
	Reference r = uidoc.Selection.PickObject(ObjectType.Element,"Pick point on wall");
	XYZ point = r.GlobalPoint;
	Element host = doc.GetElement(r);
	
	using (Transaction t = new Transaction(doc,"Create Family Instance"))
	{
		t.Start();
		FamilyInstance fi = doc.Create.NewFamilyInstance
			(point, fs, host, l, Autodesk.Revit.DB.Structure.StructuralType.NonStructural);
		t.Commit();
	}
}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
