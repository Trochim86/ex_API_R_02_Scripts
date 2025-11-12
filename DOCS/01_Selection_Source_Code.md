# 2016 Selection Source Code

**Lokalizacja pliku:** `2016+Selection+Source+Code`
**Typ:** Kod C#
**Kategoria:** Zarządzanie Zaznaczeniami

---

## Opis

Skrypt demonstruje zarządzanie zaznaczeniami elementów w aplikacji Revit. Zawiera funkcje do zaznaczania wszystkich ścian w dokumencie i wyświetlania listy zaznaczonych elementów.

---

## Główne Komponenty

### `SetSelectedElements()`
Zaznacza wszystkie ściany w aktywnym dokumencie.

**Logika:**
1. Tworzy `FilteredElementCollector` dla aktywnego dokumentu
2. Filtruje elementy po kategorii Wall
3. Zaznacza wszystkie znalezione ściany
4. Wyświetla komunikat o liczbie zaznaczonych ścian

**Kod przykładowy:**
```csharp
FilteredElementCollector collector = new FilteredElementCollector(doc);
ICollection<ElementId> wallIds = collector
    .OfCategory(BuiltInCategory.OST_Walls)
    .ToElementIds();

uidoc.Selection.SetElementIds(wallIds);
```

### `SelectedElements()`
Wyświetla listę aktualnie zaznaczonych elementów.

**Logika:**
1. Pobiera kolekcję zaznaczonych ID elementów
2. Iteruje przez każdy element
3. Zbiera nazwy elementów
4. Wyświetla listę w oknie `TaskDialog`

**Kod przykładowy:**
```csharp
ICollection<ElementId> selectedIds = uidoc.Selection.GetElementIds();
TaskDialog.Show("Selected Elements", string.Join("\n", selectedIds));
```

---

## Użyte Klasy i Interfejsy

| Klasa/Interfejs | Opis |
|-----------------|------|
| `FilteredElementCollector` | Zbiera elementy z dokumentu z opcjonalnym filtrem |
| `UIDocument` | Dostęp do bieżącego widoku i wyboru |
| `Selection` | Zarządzanie zaznaczeniami elementów |
| `TaskDialog` | Wyświetlanie dialogów informacyjnych |
| `ElementId` | Identyfikator elementu w Revit |
| `BuiltInCategory` | Wbudowane kategorie elementów |

---

## Namespaces

```csharp
using Autodesk.Revit.DB;
using Autodesk.Revit.UI;
using System.Collections.Generic;
```

---

## Przypadki Użycia

1. **Masowe zaznaczanie ścian** - do szybkiego zaznaczenia wszystkich ścian w projekcie
2. **Analiza zaznaczenia** - wyświetlenie listy wybranych elementów
3. **Operacje na zaznaczeniu** - przygotowanie do dalszych operacji na wybranych elementach

---

## Parametry i Zwracane Wartości

### `SetSelectedElements()`
| Parametr | Typ | Opis |
|----------|-----|------|
| (brak) | - | - |
| **Zwrot** | void | - |

### `SelectedElements()`
| Parametr | Typ | Opis |
|----------|-----|------|
| (brak) | - | - |
| **Zwrot** | void | Wyświetla dialog |

---

## Ograniczenia i Uwagi

⚠️ **Ograniczenia:**
- Zaznaczenie dotyczy tylko ścian
- Wymaga aktywnego dokumentu
- Zaznaczenie jest widoczne tylko w aktywnym widoku

📌 **Uwagi:**
- Transakcja nie jest wymagana do zaznaczania
- Operacja jest asynchroniczna względem UI
- Zaznaczenie jest trwałe do czasu zmiany przez użytkownika

---

## Przykład Użycia

```csharp
// Zaznacz wszystkie ściany
SetSelectedElements();

// Wyświetl listę zaznaczonych elementów
SelectedElements();
```

---

## Inne Funkcjonalności

- [Selection Filter](./04_Selection_Filter.md) - filtrowanie zaznaczenia
- [Select Element](./02_Select_Element.md) - wybór pojedynczego elementu
- [Select Edge Face](./03_Select_Edge_Face.md) - wybór geometrii elementu

---

## Źródła i Odnośniki

- **Revit API:** Selection API
- **FilteredElementCollector:** Zbieranie elementów
- **TaskDialog:** Wyświetlanie komunikatów użytkownikowi

---

## Data Utworzenia Dokumentacji

**Ostatnia aktualizacja:** 2025-11-12
**Status:** Kompletna dokumentacja
