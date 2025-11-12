# Selection Exception

**Lokalizacja pliku:** `Selection+Exception+`
**Typ:** Kod C#
**Kategoria:** Zarządzanie Zaznaczeniami

---

## Opis

Skrypt demonstruje obsługę wyjątków przy wyborze elementów. Zawiera best practices dla obsługi błędów związanych z interakcją użytkownika.

---

## Główne Komponenty

### `SelectionException()`
Główna metoda z obsługą wyjątków.

**Logika:**
1. Try: Próbuje PickObject
2. Catch `OperationCanceledException`: Użytkownik anuluje
3. Catch `ArgumentOutOfRangeException`: Nieprawidłowa operacja
4. Graceful exit jeśli anulowanie

**Kod przykładowy:**
```csharp
try
{
    Reference ref = uidoc.Selection.PickObject(ObjectType.Element);
    Element elem = doc.GetElement(ref);
    TaskDialog.Show("Success", elem.Name);
}
catch (OperationCanceledException)
{
    TaskDialog.Show("Info", "Operation cancelled by user");
}
catch (ArgumentOutOfRangeException ex)
{
    TaskDialog.Show("Error", ex.Message);
}
```

---

## Wyjątki do Obsługi

| Wyjątek | Przyczyna | Obsługa |
|---------|-----------|--------|
| `OperationCanceledException` | ESC lub anulowanie | Graceful exit |
| `ArgumentOutOfRangeException` | Nieprawidłowa operacja | Log error |
| `InvalidOperationException` | Nieprawidłowy stan | Komunikat |
| `ArgumentNullException` | Null reference | Walidacja |

---

## Namespaces

```csharp
using Autodesk.Revit.DB;
using Autodesk.Revit.UI;
using System;
```

---

## Best Practices

✅ **Rób:**
- Obsługuj `OperationCanceledException` explicite
- Wyświetlaj użytkownikowi informacje o błędzie
- Loguj wyjątki dla debugowania
- Gracefully exit na anulowanie

❌ **Nie rób:**
- Ignoruj wyjątki
- Generic catch wszystkich wyjątków
- Wyświetlaj stacktrace użytkownikowi

---

## Implementacja Try-Catch

### Podstawowa Struktura
```csharp
try
{
    // Operacja
}
catch (OperationCanceledException)
{
    // Obsługa anulowania
}
catch (Exception ex)
{
    // Obsługa innych błędów
    TaskDialog.Show("Error", ex.Message);
}
```

### Z Finally
```csharp
try
{
    // Operacja
}
catch (OperationCanceledException)
{
    // Anulowanie
}
finally
{
    // Cleanup niezależnie od wyniku
}
```

---

## Przypadki Użycia

1. **Interaktywne komendy** - obsługa anulowania użytkownika
2. **Workflow** - kontynuacja pracy po błędzie
3. **Logging** - śledzenie błędów
4. **User feedback** - komunikacja ze użytkownikiem

---

## Zaawansowana Obsługa

### Multiple Exceptions
```csharp
try
{
    Reference ref = uidoc.Selection.PickObject(ObjectType.Element);
}
catch (OperationCanceledException)
{
    return Result.Cancelled;
}
catch (ArgumentException ex)
{
    TaskDialog.Show("Error", "Invalid selection");
    return Result.Failed;
}
catch (Exception ex)
{
    TaskDialog.Show("Unexpected Error", ex.Message);
    return Result.Failed;
}
```

### Retry Logic
```csharp
int maxAttempts = 3;
int attempts = 0;

while (attempts < maxAttempts)
{
    try
    {
        Reference ref = uidoc.Selection.PickObject(ObjectType.Element);
        break; // Success
    }
    catch (OperationCanceledException)
    {
        attempts++;
    }
}
```

---

## Inne Funkcjonalności

- [Select Element](./02_Select_Element.md) - wybór bez obsługi
- [Selection Filter](./04_Selection_Filter.md) - filtrowanie
- [2016 Selection Source Code](./01_Selection_Source_Code.md) - zaznaczanie

---

## Źródła i Odnośniki

- **Revit API:** Selection API
- **Exception Handling:** C# Best Practices
- **OperationCanceledException:** Anulowanie operacji

---

## Data Utworzenia Dokumentacji

**Ostatnia aktualizacja:** 2025-11-12
**Status:** Kompletna dokumentacja
