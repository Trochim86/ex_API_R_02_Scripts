# Drafting Views That Contain CAD Links

## Metadata
- **Plik źródłowy:** `drafting+views+that+contain+cad+links.txt`
- **Typ:** C#
- **Kategoria:** Widoki i Linki
- **Numer:** 24

## Opis

Filtrowanie widoków roboczych zawierających linkowane pliki CAD z użyciem zaawansowanych kwerend LINQ.

## Główne komponenty i funkcje

### Metody

- `draftingViewsWithLinks()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `Document`
- `Element`
- `FilteredElementCollector`
- `TaskDialog`
- `UIDocument`
- `View`
- `ViewDrafting`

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

1. Audyt importów CAD w projekcie
2. Zarządzanie linkami zewnętrznymi
3. Identyfikacja widoków z referencjami CAD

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
// can you filter the Drafting Views that have CADlink elements?
public void draftingViewsWithLinks()
{
	Document doc = this.ActiveUIDocument.Document;
	
	IEnumerable<Element> allImports = new FilteredElementCollector(doc)
		.OfClass(typeof(ImportInstance));

	// By adding the Cast, the imports are converted from the more generic 'Element' class
	// to the ImportInstance class
	// This lets us access the ImportInstance.IsLinked Property 
	IEnumerable<Element> allImportsThatAreLinked = new FilteredElementCollector(doc)
		.OfClass(typeof(ImportInstance))
		.Cast<ImportInstance>()
		.Where(q => q.IsLinked);
						
	// Here the Where clause is expanded so that the results contain only the ImportInstances
	// whose 'owner view' is a drafting view
	IEnumerable<Element> allImportsThatAreLinkedAndOwnedByDraftingViews = new FilteredElementCollector(doc)
		.OfClass(typeof(ImportInstance))
		.Cast<ImportInstance>()
		.Where(q => q.IsLinked && doc.GetElement(q.OwnerViewId) is ViewDrafting);
	
	// Adding the Select clause changes what items the list contains
	// Instead of getting a list of imports, we now get a list of the Views that own the imports
	// https://www.dotnetperls.com/select
	// https://www.tutorialspoint.com/chash-linq-select-method
	IEnumerable<Element> viewsThatContainLinkedImports = new FilteredElementCollector(doc)
		.OfClass(typeof(ImportInstance))
		.Cast<ImportInstance>()
		.Where(q => q.IsLinked && doc.GetElement(q.OwnerViewId) is ViewDrafting)
		.Select(q => doc.GetElement(q.OwnerViewId));

//			 A view can have more than one linked import, so Distinct is used to remove duplicates
//			 string.Join returns a string that has the delimiter inserted between each item in the list
	 TaskDialog.Show("Views", string.Join(",", viewsThatContainLinkedImports.Select(q => q.Name).Distinct()));
}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
