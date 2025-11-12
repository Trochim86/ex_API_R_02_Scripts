# Family Type Parameter With Error Handling

## Metadata
- **Plik źródłowy:** `Family+Type+Parameter+With+Error+Handling`
- **Typ:** C#
- **Kategoria:** Zarządzanie Rodzinami
- **Numer:** 12

## Opis

Demonstracja pracy z parametrami typów rodzin, tworzenia nowych typów i ustawiania wartości parametrów z obsługą błędów.

## Główne komponenty i funkcje

### Metody

- `newtype()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `BuiltInParameter`
- `Document`
- `Family`
- `FamilyType`
- `Parameter`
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

1. Automatyczne tworzenie wariantów rodzin
2. Batch processing parametrów typów
3. Konfiguracja rodzin do różnych standardów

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
public void newtype()
{
	Document doc = this.ActiveUIDocument.Document;
	using (Transaction t = new Transaction(doc, "family test"))
	{
		t.Start();
		FamilyManager mgr = doc.FamilyManager;
		
		
		string parameterName = "New Parameter";
		
		// get the family parameter with this name, if it exists
		FamilyParameter param = mgr.Parameters.Cast<FamilyParameter>().FirstOrDefault(q => q.Definition.Name == parameterName);
		// FirstOrDefault returns null if the parameter doesn't exist - in that case, create the family parameter
		if (param == null)
		{
			param = mgr.AddParameter("New Parameter", BuiltInParameterGroup.PG_DATA, ParameterType.Text, false);
		}
		
		for (int i = 1; i < 5; i++)
		{
			string newTypeName = i.ToString();
			
			// check if a family type exists with this name
			FamilyType newType = mgr.Types.Cast<FamilyType>().FirstOrDefault(q => q.Name == newTypeName);
			// FirstOrDefault returns null if the FamilyType does not exist - in that case, create the FamilyType
			if (newType == null)
				newType = mgr.NewType(i.ToString());
			
			mgr.CurrentType = newType;
			mgr.Set(param, "this value " + i);
		}
		
		t.Commit();
	}
}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
