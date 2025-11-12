# Delete All Views

## Metadata
- **Plik źródłowy:** `Delete+All+Views`
- **Typ:** C#
- **Kategoria:** Zarządzanie Widokami
- **Numer:** 31

## Opis

Masowe usuwanie widoków z projektu z zachowaniem jednego widoku roboczego jako aktywnego.

## Główne komponenty i funkcje

### Metody

- `DeleteViews()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `Document`
- `Element`
- `FilteredElementCollector`
- `Transaction`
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

1. Czyszczenie projektów przed publikacją
2. Usuwanie nieużywanych widoków
3. Optymalizacja rozmiaru plików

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

⚠ **Operacje usuwania są nieodwracalne** - zawsze twórz backup przed testowaniem
⚠ **Transakcje muszą być zakończone** - niezakończone transakcje mogą zablokować dokument
⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit

## Kod źródłowy

```csharp
public void DeleteViews()
		{
			UIDocument uidoc = this.ActiveUIDocument;
			Document doc = uidoc.Document;	
			
			ViewDrafting newView = null;
			
			using (TransactionGroup tg = new TransactionGroup(doc, "Delete Views"))
			{
				tg.Start();
				// create new empty drafting view so that will not be deleted
				using (Transaction t = new Transaction(doc, "Create drafting view"))
				{
					t.Start();
					newView = doc.Create.NewViewDrafting();
					newView.Name = "RVT has been cleaned at " + DateTime.Now.ToString().Replace(":","-").Replace("/","_");
					t.Commit();
				}
				
				// activate this new view
				uidoc.ActiveView = newView;
				
				using (Transaction t = new Transaction(doc, "Delete"))
				{
					t.Start();
					
					// create a loop in which all views will be deleted
					while (true)
					{
						// build a list of all views, excluding
						// - the newly created drafting view
						// - views with ViewType = ProjectBrowser, SystemBrowser, Undefined, and Internal
						// - view templates
						IList<View> viewlist = new FilteredElementCollector(doc)
							.OfClass(typeof(View))
							.Cast<View>()
							.Where(q => q.Id != newView.Id && q.ViewType != ViewType.ProjectBrowser && q.ViewType != ViewType.SystemBrowser && q.ViewType != ViewType.Undefined && q.ViewType != ViewType.Internal && q.IsTemplate == false)
							.ToList();
						
						// if this view list is empty, break out of the while loop
						if (viewlist.Count == 0)
							break;
						
						// delete the first view in the list
						doc.Delete(viewlist.First().Id);
					}
					
					t.Commit();
				}
				tg.Assimilate();
			}
		}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
