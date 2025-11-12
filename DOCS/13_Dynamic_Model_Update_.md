# Dynamic Model Update

## Metadata
- **Plik źródłowy:** `Dynamic+Model+Update+`
- **Typ:** C#
- **Kategoria:** Updaters
- **Numer:** 13

## Opis

Implementacja IUpdater do automatycznego reagowania na zmiany w modelu, demonstrująca użycie TextNoteType jako przykładu.

## Główne komponenty i funkcje

### Metody

- `Execute()` - metoda do wykonania operacji
- `GetAdditionalInformation()` - metoda do wykonania operacji
- `GetChangePriority()` - metoda do wykonania operacji
- `GetUpdaterId()` - metoda do wykonania operacji
- `GetUpdaterName()` - metoda do wykonania operacji
- `RegisterUpdater()` - metoda do wykonania operacji
- `UnregisterUpdater()` - metoda do wykonania operacji

### Klasy

- `TextTypeUpdater` - klasa implementująca funkcjonalność

## Użyte klasy i interfejsy

### Klasy Revit API
- `Document`
- `Element`
- `ElementId`
- `Parameter`
- `TaskDialog`
- `UpdaterData`
- `UpdaterId`
- `UpdaterRegistry`
- `Wall`

### Klasy własne
- `TextTypeUpdater`

### Implementowane interfejsy
- `IUpdater`

## Namespaces

```csharp
// Brak using statements
```

## Parametry i wartości zwracane

### IExternalCommand.Execute
**Parametry wejściowe:**
- `ExternalCommandData commandData` - dane kontekstowe komendy
- `ref string message` - komunikat błędu (out)
- `ElementSet elementSet` - zbiór elementów problematycznych

**Zwraca:** `Result` - status wykonania (Succeeded/Failed/Cancelled)

### IUpdater.Execute
**Parametry wejściowe:**
- `UpdaterData data` - dane o zmianach w dokumencie

**Zwraca:** `void`

## Przypadki użycia

1. Automatyzacja powtarzalnych zadań w Revit
2. Zwiększenie efektywności pracy
3. Standaryzacja procesów modelowania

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

⚠ **Operacje usuwania są nieodwracalne** - zawsze twórz backup przed testowaniem
⚠ **Updater'y działają automatycznie** - uważaj na nieskończone pętle wywołań
⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit

## Kod źródłowy

```csharp
public class TextTypeUpdater : IUpdater
		{
		    static AddInId m_appId;
		    static UpdaterId m_updaterId;
		    // constructor takes the AddInId for the add-in associated with this updater
		    public TextTypeUpdater(AddInId id)
		    {
		        m_appId = id;
		        // every Updater must have a unique ID
		        m_updaterId = new UpdaterId(m_appId, new Guid("FBFBF6B2-4C06-42d4-97C1-D1B4EB593EFF"));
		    }
		    public void Execute(UpdaterData data)
		    {
		        Document doc = data.GetDocument();
		
		        // loop through the list of added elements
		        foreach (ElementId addedElemId in data.GetAddedElementIds())
		        {
		        	TextNoteType textNoteType = doc.GetElement(addedElemId) as TextNoteType;
	            	string name = textNoteType.Name;
	            	doc.Delete(addedElemId);
	            	TaskDialog.Show("New Element Deleted!", "Text type '" + name + "' has been deleted. Please use existing text types in the template.");
		        }
		    }
		    public string GetAdditionalInformation(){return "Text note type check";}
		    public ChangePriority GetChangePriority(){return ChangePriority.FloorsRoofsStructuralWalls;}
		    public UpdaterId GetUpdaterId(){return m_updaterId;}
		    public string GetUpdaterName(){return "Text note type";}
		}
		
		public void RegisterUpdater()
		{
		    TextTypeUpdater updater = new TextTypeUpdater(this.Application.ActiveAddInId);
		    UpdaterRegistry.RegisterUpdater(updater);
		
		    // Trigger will occur only for TextNoteType elements
		    ElementClassFilter textNoteTypeFilter = new ElementClassFilter(typeof(TextNoteType));
		
		    // GetChangeTypeElementAddition specifies that the triggger will occur when elements are added
		    // Other options are GetChangeTypeAny, GetChangeTypeElementDeletion, GetChangeTypeGeometry, GetChangeTypeParameter
		    UpdaterRegistry.AddTrigger(updater.GetUpdaterId(), textNoteTypeFilter, Element.GetChangeTypeElementAddition());
		}
		
		public void UnregisterUpdater()
		{
		    TextTypeUpdater updater = new TextTypeUpdater(this.Application.ActiveAddInId);
		    UpdaterRegistry.UnregisterUpdater(updater.GetUpdaterId());
		}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
