# Run External Command From Other External Command

## Metadata
- **Plik źródłowy:** `Run+External+Command+From+Other+External+Command`
- **Typ:** C#
- **Kategoria:** Wzorce Projektowe
- **Numer:** 21

## Opis

Podstawowa implementacja IExternalCommand - punkt wejścia dla komend wykonywanych w Revit.

## Główne komponenty i funkcje

### Metody

- `a()` - metoda do wykonania operacji
- `b()` - metoda do wykonania operacji
- `Execute()` - metoda do wykonania operacji
- `Execute()` - metoda do wykonania operacji
- `Execute()` - metoda do wykonania operacji

### Klasy

- `a` - klasa implementująca funkcjonalność
- `and` - klasa implementująca funkcjonalność
- `b` - klasa implementująca funkcjonalność
- `c` - klasa implementująca funkcjonalność
- `implementation` - klasa implementująca funkcjonalność
- `public` - klasa implementująca funkcjonalność

## Użyte klasy i interfejsy

### Klasy Revit API
- `Element`
- `TaskDialog`
- `Transaction`

### Klasy własne
- `a`
- `and`
- `b`
- `c`
- `implementation`
- `public`

### Implementowane interfejsy
- `IExternalCommand`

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

⚠ **Transakcje muszą być zakończone** - niezakończone transakcje mogą zablokować dokument
⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit

## Kod źródłowy

```csharp
// The question was asked "In this ribbon example you've got a button that performs function "one" and a button for function "two". Is it possible to create a third button that runs the two functions consecutively?"

// The code below shows a solution that involves moving the implementation of each command out of the body of the IExternalCommand class and into a method of an "implementation" class

    public static class implementation
    {
        public static void a()
        {
            TaskDialog.Show("a", "a");
        }

        public static void b()
        {
            TaskDialog.Show("b", "b");
        }
    }

    [Autodesk.Revit.Attributes.Transaction(Autodesk.Revit.Attributes.TransactionMode.Manual)]
    public class a : IExternalCommand
    {
        static AddInId appId = new AddInId(new Guid("B37a12A3-721A-4207-8C1A-891189513353"));
        public Result Execute(ExternalCommandData commandData, ref string message, ElementSet elementSet)
        {
            implementation.a();
            return Result.Succeeded;
        }
    }

    [Autodesk.Revit.Attributes.Transaction(Autodesk.Revit.Attributes.TransactionMode.Manual)]
    public class b : IExternalCommand
    {
        static AddInId appId = new AddInId(new Guid("B37b12A3-721A-4207-8C1A-891189513353"));
        public Result Execute(ExternalCommandData commandData, ref string message, ElementSet elementSet)
        {
            implementation.b();
            return Result.Succeeded;
        }
    }

    [Autodesk.Revit.Attributes.Transaction(Autodesk.Revit.Attributes.TransactionMode.Manual)]
    public class c : IExternalCommand
    {
        static AddInId appId = new AddInId(new Guid("B37b12A3-721A-4107-8C1A-891189513353"));
        public Result Execute(ExternalCommandData commandData, ref string message, ElementSet elementSet)
        {
            implementation.a();
            implementation.b();
            return Result.Succeeded;
        }
    }
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
