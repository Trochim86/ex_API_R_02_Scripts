# Deletion Elements

## Metadata
- **Plik źródłowy:** `Deletion+Elements`
- **Typ:** C#
- **Kategoria:** Usuwanie Elementów
- **Numer:** 32

## Opis

Podgląd elementów, które zostaną usunięte jako efekt uboczny usunięcia wybranego elementu.

## Główne komponenty i funkcje

### Metody

- `deletionElements()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `Document`
- `Element`
- `ElementId`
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

1. Automatyzacja powtarzalnych zadań w Revit
2. Zwiększenie efektywności pracy
3. Standaryzacja procesów modelowania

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

⚠ **Operacje usuwania są nieodwracalne** - zawsze twórz backup przed testowaniem
⚠ **Transakcje muszą być zakończone** - niezakończone transakcje mogą zablokować dokument
⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit

## Kod źródłowy

```csharp
public void deletionElements()
		{
			UIDocument uidoc = this.ActiveUIDocument;
			Document doc = uidoc.Document;
			Element e = doc.GetElement(uidoc.Selection.PickObject(ObjectType.Element,"Pick element to see deletion children"));
			IList<ElementId> ids = new List<ElementId>();
			using (Transaction t = new Transaction(doc,"temp"))
			{
				t.Start();
				
				// doc.Delete returns the set of all elements that will be deleted as a result of deleting the specified element
				ids = doc.Delete(e.Id).ToList();
				
				// rollback the transaction to undo the element deletion
				t.RollBack();
			}
			
			// create a SelElementSet with the elements that would have been deleted
			SelElementSet selset = SelElementSet.Create();
			foreach (ElementId id in ids)
			{
				selset.Add(doc.GetElement(id));
			}
			
			// set the selected items to be those elements in the SelElementSet
			uidoc.Selection.Elements = selset;
		}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
