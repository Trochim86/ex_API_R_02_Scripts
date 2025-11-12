# Selection Filter

**Lokalizacja pliku:** `Selection+Filter+`
**Typ:** Kod C#
**Kategoria:** Zarządzanie Zaznaczeniami

---

## Opis

Skrypt demonstruje implementację filtrowania wyboru do określonych kategorii elementów. Użytkownik może wybrać tylko ściany lub podłogi, inne elementy są niedostępne do wyboru.

---

## Główne Komponenty

### `GenericSelectionFilter : ISelectionFilter`
Klasa implementująca interfejs filtrowania.

**Interfejs:**
```csharp
public class GenericSelectionFilter : ISelectionFilter
{
    public bool AllowElement(Element elem)
    {
        // Zwraca true jeśli element może być wybrany
    }

    public bool AllowReference(Reference refer, XYZ point)
    {
        // Zwraca true jeśli referencja może być wybrana
    }
}
```

### `selectElementWithFilter()`
Główna metoda używająca filtra.

**Logika:**
1. Tworzy instancję GenericSelectionFilter
2. Wyświetla PickObject z filtrem
3. Umożliwia wybór tylko ścian i podłóg
4. Inne kategorie są niemożliwe do wybrania

---

## Użyte Klasy i Interfejsy

| Klasa/Interfejs | Opis |
|-----------------|------|
| `ISelectionFilter` | Interfejs do filtrowania wyboru |
| `AllowElement()` | Metoda walidacji elementu |
| `AllowReference()` | Metoda walidacji referencji |
| `BuiltInCategory` | Wbudowane kategorie |
| `PickObject()` | Wybór z filtrem |

---

## Namespaces

```csharp
using Autodesk.Revit.DB;
using Autodesk.Revit.UI;
using Autodesk.Revit.UI.Selection;
```

---

## Kategorie do Filtrowania

### Obsługiwane Kategorie
```csharp
BuiltInCategory.OST_Walls        // Ściany
BuiltInCategory.OST_Floors       // Podłogi
BuiltInCategory.OST_Doors        // Drzwi
BuiltInCategory.OST_Windows      // Okna
BuiltInCategory.OST_Columns      // Słupy
BuiltInCategory.OST_StructuralFraming // Belki
```

---

## Implementacja Filtra

### Filtrowanie po Kategorii
```csharp
public bool AllowElement(Element elem)
{
    return elem.Category.Name == "Walls" ||
           elem.Category.Name == "Floors";
}
```

### Filtrowanie po BuiltInCategory
```csharp
public bool AllowElement(Element elem)
{
    return elem.Category.Id.IntegerValue ==
           (int)BuiltInCategory.OST_Walls;
}
```

### Filtrowanie po Typie
```csharp
public bool AllowElement(Element elem)
{
    return elem is Wall || elem is Floor;
}
```

---

## Przypadki Użycia

1. **Ograniczenie wyboru** - użytkownik może wybrać tylko określone elementy
2. **Optymalizacja workflow** - szybszy wybór właściwych elementów
3. **Validacja** - zapobieganie błędom w wyborze
4. **UI/UX** - lepsza intuicyjność dla użytkownika

---

## Przykład Pełnej Implementacji

```csharp
public class WallFloorFilter : ISelectionFilter
{
    public bool AllowElement(Element elem)
    {
        return (elem is Wall || elem is Floor);
    }

    public bool AllowReference(Reference refer, XYZ point)
    {
        return true; // Zezwól na referencje
    }
}

// Użycie:
WallFloorFilter filter = new WallFloorFilter();
Reference ref = uidoc.Selection.PickObject(ObjectType.Element, filter);
```

---

## Zaawansowane Filtrowanie

### Filtrowanie po Parametrach
```csharp
public bool AllowElement(Element elem)
{
    Parameter param = elem.LookupParameter("Mark");
    if (param != null && param.HasValue)
    {
        return param.AsString().StartsWith("A");
    }
    return false;
}
```

### Filtrowanie po Worksetcie
```csharp
public bool AllowElement(Element elem)
{
    return elem.Workset.Name == "Architecture";
}
```

### Filtrowanie po Właściwości Materiału
```csharp
public bool AllowElement(Element elem)
{
    if (elem is Wall wall)
    {
        return wall.WallType.Name.Contains("Brick");
    }
    return false;
}
```

---

## Obsługa Błędów

| Wyjątek | Przyczyna | Rozwiązanie |
|---------|-----------|------------|
| `OperationCanceledException` | Anulowanie | Obsługa Try-Catch |
| `InvalidOperationException` | Brak elementów do wyboru | Komunikat dla użytkownika |

---

## Wiele Filtrów

### Łączenie Warunków (OR)
```csharp
public bool AllowElement(Element elem)
{
    return elem.Category.Name == "Walls" ||
           elem.Category.Name == "Floors" ||
           elem.Category.Name == "Doors";
}
```

### Łączenie Warunków (AND)
```csharp
public bool AllowElement(Element elem)
{
    return elem is Wall &&
           !elem.Name.StartsWith("Temp");
}
```

---

## Inne Funkcjonalności

- [Select Element](./02_Select_Element.md) - wybór bez filtra
- [2016 Selection Source Code](./01_Selection_Source_Code.md) - zaznaczanie
- [Selection Exception](./05_Selection_Exception.md) - obsługa błędów

---

## Źródła i Odnośniki

- **Revit API:** ISelectionFilter
- **Selection API:** PickObject
- **Categories:** BuiltInCategory

---

## Data Utworzenia Dokumentacji

**Ostatnia aktualizacja:** 2025-11-12
**Status:** Kompletna dokumentacja
