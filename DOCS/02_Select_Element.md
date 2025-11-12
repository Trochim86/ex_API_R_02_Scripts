# Select Element

**Lokalizacja pliku:** `Select+Element`
**Typ:** Kod C#
**Kategoria:** Zarządzanie Zaznaczeniami

---

## Opis

Skrypt demonstruje podstawową funkcjonalność wybierania pojedynczego elementu z dokumentu Revit i wyświetlania jego właściwości (nazwa, ID, opcja projektowa).

---

## Główne Komponenty

### `selectElement()`
Pozwala użytkownikowi wybrać element z widoku i wyświetla jego właściwości.

**Logika:**
1. Użytkownik wybiera element klikając w widok
2. Pobranie referencji do wybranego elementu
3. Konwersja referencji na Element
4. Wyodrębnienie właściwości:
   - Nazwa elementu
   - ID elementu
   - Opcja projektowa (jeśli istnieje)
5. Wyświetlenie informacji w TaskDialog

**Kod przykładowy:**
```csharp
Reference ref = uidoc.Selection.PickObject(ObjectType.Element);
Element element = doc.GetElement(ref);

string name = element.Name;
ElementId id = element.Id;
Parameter designOption = element.get_Parameter(BuiltInParameter.DESIGN_OPTION);

TaskDialog.Show("Element Info",
    $"Name: {name}\nID: {id}\nDesign Option: {designOption?.AsString() ?? "None"}");
```

---

## Użyte Klasy i Interfejsy

| Klasa/Interfejs | Opis |
|-----------------|------|
| `UIDocument.Selection` | Zarządzanie wyborem elementów |
| `PickObject()` | Interaktywny wybór obiektu |
| `Reference` | Referencja do elementu |
| `Element` | Bazowa klasa wszystkich elementów |
| `Parameter` | Parametry elementu |
| `TaskDialog` | Wyświetlanie wyników |

---

## Namespaces

```csharp
using Autodesk.Revit.DB;
using Autodesk.Revit.UI;
```

---

## Parametry Metody

### `selectElement()`
| Parametr | Typ | Opis |
|----------|-----|------|
| (brak) | - | - |
| **Zwrot** | void | Wyświetla dialog z informacjami |

---

## Opcje Projektowe (Design Options)

Skrypt obsługuje parametr `DESIGN_OPTION` który zawiera informację o opcji projektowej elementu.

**Obsługa:**
```csharp
Parameter designOption = element.get_Parameter(BuiltInParameter.DESIGN_OPTION);
if (designOption != null && designOption.HasValue)
{
    string optionName = designOption.AsString();
}
else
{
    // Element nie ma przypisanej opcji
}
```

---

## Wyjątki i Obsługa Błędów

| Wyjątek | Przyczyna | Rozwiązanie |
|---------|-----------|------------|
| `OperationCanceledException` | Użytkownik anuluje wybór | Obsłużyć gracefully |
| `ArgumentException` | Nieprawidłowa referencja | Walidacja reference |

---

## Przypadki Użycia

1. **Analiza właściwości elementu** - szybkie sprawdzenie informacji
2. **Debugging** - weryfikacja ID i nazwy elementu
3. **Integracja workflow** - wybór elementu jako punkt wyjścia dla dalszych operacji
4. **Weryfikacja opcji projektowych** - sprawdzenie przynależności do Design Option

---

## Rozszerzenia i Modyfikacje

### Wyświetlanie Więcej Właściwości
```csharp
string info = $@"
Name: {element.Name}
ID: {element.Id}
Type: {element.GetType().Name}
Category: {element.Category?.Name}
";
```

### Filtrowanie do Kategorii
```csharp
ObjectType.Element  // Dowolny element
ObjectType.Face     // Ściany geometryczne
ObjectType.Edge     // Krawędzie
```

---

## Właściwości Elementu

Dostępne właściwości do wyświetlenia:

| Właściwość | Typ | Opis |
|-----------|-----|------|
| `Name` | string | Nazwa elementu |
| `Id` | ElementId | Unikalny ID |
| `Category` | Category | Kategoria |
| `Owner` | Element | Element właściciel (dla instancji) |
| `Document` | Document | Dokument zawierający element |

---

## Zaawansowane Opcje

### Pobieranie Parametrów
```csharp
foreach (Parameter param in element.Parameters)
{
    string paramName = param.Definition.Name;
    string paramValue = param.AsValueString();
}
```

### Konwersja do Konkretnego Typu
```csharp
if (element is Wall wall)
{
    // Właściwości ścian
    double height = wall.get_Parameter(BuiltInParameter.WALL_HEIGHT_TYPE).AsDouble();
}
```

---

## Inne Funkcjonalności

- [2016 Selection Source Code](./01_Selection_Source_Code.md) - zaznaczanie grupowe
- [Select Edge Face](./03_Select_Edge_Face.md) - wybór geometrii
- [Selection Filter](./04_Selection_Filter.md) - filtrowanie wyboru

---

## Źródła i Odnośniki

- **Revit API:** Selection API
- **PickObject:** Interaktywny wybór
- **Element Properties:** Właściwości bazowe

---

## Data Utworzenia Dokumentacji

**Ostatnia aktualizacja:** 2025-11-12
**Status:** Kompletna dokumentacja
