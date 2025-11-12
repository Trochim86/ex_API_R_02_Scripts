# External Command

## Metadata
- **Plik źródłowy:** `External+Command+`
- **Typ:** C#
- **Kategoria:** Podstawy API
- **Numer:** 17

## Opis

Podstawowa implementacja IExternalCommand - punkt wejścia dla komend wykonywanych w Revit.

## Główne komponenty i funkcje

### Metody

- `Execute()` - metoda do wykonania operacji

### Klasy

- `basicForm` - klasa implementująca funkcjonalność

## Użyte klasy i interfejsy

### Klasy Revit API
- `Document`
- `Element`
- `Transaction`
- `UIDocument`
- `XYZ`

### Klasy własne
- `basicForm`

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
[Autodesk.Revit.Attributes.Transaction(Autodesk.Revit.Attributes.TransactionMode.Manual)]
public class basicForm : IExternalCommand
{
    static AddInId appId = new AddInId(new Guid("1CE34AFE-E1AC-446C-8BBB-F6BE4AF892CB"));
    public Result Execute(ExternalCommandData commandData, ref string message, ElementSet elementSet)
    {
        UIDocument uidoc = commandData.Application.ActiveUIDocument;
        Document doc = uidoc.Document;
        Element e = doc.GetElement(uidoc.Selection.PickObject(ObjectType.Element));

        double distance = 0;
        bool isHoriz = false;

        using (myNewForm thisForm = new myNewForm())
        {
            thisForm.ShowDialog();
            if (thisForm.DialogResult == System.Windows.Forms.DialogResult.Cancel)
            {
                return Result.Cancelled;
            }
            distance = thisForm.getDistance();
            isHoriz = thisForm.isHoriztonal();
        }

        XYZ moveVector = null;
        if (isHoriz)
            moveVector = XYZ.BasisX.Multiply(distance);
        else
            moveVector = XYZ.BasisY.Multiply(distance);

        using (Transaction t = new Transaction(doc, "Move Object"))
        {
            t.Start();
            ElementTransformUtils.MoveElement(doc, e.Id, moveVector);
            t.Commit();
        }

        return Result.Succeeded;
    }
}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
