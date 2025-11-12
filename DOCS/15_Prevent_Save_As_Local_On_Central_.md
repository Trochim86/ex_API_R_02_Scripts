# Prevent Save As Local On Central

## Metadata
- **Plik źródłowy:** `Prevent+Save+As+Local+On+Central+`
- **Typ:** C#
- **Kategoria:** Worksharing i Events
- **Numer:** 15

## Opis

Handler wydarzeń chroniący przed przypadkowym nadpisaniem pliku centralnego lokalną kopią w projektach worksharing.

## Główne komponenty i funkcje

### Metody

- `dontSaveOverCentral_Register()` - metoda do wykonania operacji
- `dontSaveOverCentral()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `Document`
- `TaskDialog`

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

⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit

## Kod źródłowy

```csharp
// registering the event would typically be done during startup of an external application
		// but for the sake of simplicity in this example it will be its own command
		public void dontSaveOverCentral_Register()
		{
			this.Application.DocumentSavingAs += new EventHandler<DocumentSavingAsEventArgs>(dontSaveOverCentral);
		}
		
		// need to add "using Autodesk.Revit.DB.Events"
		private void dontSaveOverCentral(object sender, DocumentSavingAsEventArgs args)
		{
			Document doc = args.Document;
			
			// if not workshared don't do anything
			if (!doc.IsWorkshared)
				return;
			
			string pathToSave = args.PathName; // Target path to which the document is to be saved.
			
			ModelPath centralModelPath = doc.GetWorksharingCentralModelPath(); //Gets the central model path of the worksharing model. 
			string centralPath = ModelPathUtils.ConvertModelPathToUserVisiblePath(centralModelPath);
			
			if (pathToSave == centralPath)
			{
				if (args.Cancellable) // This event is cancellable, except when it is raised during close of the application. 
				{
					TaskDialog.Show("Alert","Save Cancelled. Do not save the local file on the central file.\n" + pathToSave);
					args.Cancel();
				}
				else // should never happen
				{
					TaskDialog.Show("Alert","Save cannot be Cancelled. Local file being saved on the central file.\n" + pathToSave);
				}
			}
		}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
