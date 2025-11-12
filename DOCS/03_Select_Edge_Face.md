# Select Edge Face

**Lokalizacja pliku:** `Select+Edge+Face+`
**Typ:** Kod C#
**Kategoria:** Zarządzanie Zaznaczeniami

---

## Opis

Skrypt demonstruje wybieranie krawędzi i ścian z geometrii elementów Revit. Zawiera funkcje do interaktywnego wyboru tych geometrycznych komponentów i obliczania ich właściwości (powierzchnia ścian, długość krawędzi).

---

## Główne Komponenty

### `selectFace()`
Umożliwia wybranie ścianki geometrycznej i wyświetlenie jej powierzchni.

**Logika:**
1. Użytkownik wybiera ścianę klikając w widok
2. Pobranie referencji do ścianki geometrycznej
3. Konwersja referencji na Face
4. Obliczenie powierzchni ścianki
5. Wyświetlenie wyniku

**Kod przykładowy:**
```csharp
Reference ref = uidoc.Selection.PickObject(ObjectType.Face);
Element element = doc.GetElement(ref);
Face face = element.GetGeometryObjectFromReference(ref) as Face;
double area = face.Area;

TaskDialog.Show("Face Area", $"Area: {area}");
```

### `selectEdge()`
Umożliwia wybranie krawędzi geometrycznej i wyświetlenie jej długości.

**Logika:**
1. Użytkownik wybiera krawędź klikając w widok
2. Pobranie referencji do krawędzi
3. Konwersja referencji na Edge
4. Obliczenie długości krawędzi
5. Wyświetlenie wyniku

**Kod przykładowy:**
```csharp
Reference ref = uidoc.Selection.PickObject(ObjectType.Edge);
Element element = doc.GetElement(ref);
Edge edge = element.GetGeometryObjectFromReference(ref) as Edge;
double length = edge.Length;

TaskDialog.Show("Edge Length", $"Length: {length}");
```

---

## Użyte Klasy i Interfejsy

| Klasa/Interfejs | Opis |
|-----------------|------|
| `ObjectType.Face` | Typ selekcji dla ścian |
| `ObjectType.Edge` | Typ selekcji dla krawędzi |
| `Face` | Geometria powierzchniowa |
| `Edge` | Geometria krawędziowa |
| `GetGeometryObjectFromReference()` | Konwersja referencji na geometrię |
| `GeometryObject` | Bazowa klasa geometrii |

---

## Namespaces

```csharp
using Autodesk.Revit.DB;
using Autodesk.Revit.UI;
using Autodesk.Revit.UI.Selection;
```

---

## Parametry Metod

### `selectFace()`
| Parametr | Typ | Opis |
|----------|-----|------|
| (brak) | - | - |
| **Zwrot** | void | Wyświetla dialog z powierzchnią |

### `selectEdge()`
| Parametr | Typ | Opis |
|----------|-----|------|
| (brak) | - | - |
| **Zwrot** | void | Wyświetla dialog z długością |

---

## Właściwości Geometrii

### Face (Ściana)
| Właściwość | Typ | Opis |
|-----------|-----|------|
| `Area` | double | Powierzchnia w jednostkach projektu |
| `Normal` | XYZ | Wektor normalny ścianki |
| `GetBoundingBox()` | BoundingBoxUV | Prostokątny obszar |
| `Evaluate()` | XYZ | Punkt na powierzchni |

### Edge (Krawędź)
| Właściwość | Typ | Opis |
|-----------|-----|------|
| `Length` | double | Długość w jednostkach projektu |
| `GetEndPoint()` | XYZ | Punkt końcowy (start/end) |
| `AsCurve()` | Curve | Krzywa bazowa krawędzi |

---

## Przypadki Użycia

1. **Analiza powierzchni** - obliczenie powierzchni ścian dla szacunków
2. **Pomiary długości** - do weryfikacji wymiarów
3. **Analiza geometrii** - prac z geometrią elementów
4. **Validation** - sprawdzenie poprawności geometrii

---

## Wyjątki i Obsługa Błędów

| Wyjątek | Przyczyna | Rozwiązanie |
|---------|-----------|------------|
| `OperationCanceledException` | Anulowanie wyboru | Obsługa Try-Catch |
| `InvalidOperationException` | Nieprawidłowa referencja | Walidacja referencji |
| `Autodesk.Revit.Exceptions.InvalidObjectException` | Geometry nie dostępna | Obsługa wyjątku |

---

## Jednostki

⚠️ **Ważne:** Revit API zwraca wartości w jednostkach wewnętrznych (feet).

**Konwersja:**
```csharp
double areaInSquareFeet = face.Area;
double areaInSquareMeters = face.Area * 0.092903; // feet² → m²
double lengthInFeet = edge.Length;
double lengthInMeters = edge.Length * 0.3048;    // feet → m
```

---

## Zaawansowane Operacje

### Pobieranie Normalnej do Ścianki
```csharp
XYZ normal = face.Normal;
// Kierunek perpendykularna do ścianki
```

### Testowanie Punktu na Ściance
```csharp
double u, v;
XYZ closestPoint = face.Project(testPoint, out u, out v);
// Zwraca najbliższy punkt na ściance
```

### Iteracja Przez Wszystkie Ścianki Elementu
```csharp
Element element = doc.GetElement(ref);
GeometryElement geom = element.get_Geometry(new Options());
foreach (GeometryObject gObj in geom)
{
    Solid solid = gObj as Solid;
    if (solid != null)
    {
        foreach (Face face in solid.Faces)
        {
            // Przetwórz każdą ścianę
        }
    }
}
```

---

## Inne Funkcjonalności

- [Select Element](./02_Select_Element.md) - wybór całego elementu
- [2016 Selection Source Code](./01_Selection_Source_Code.md) - zaznaczanie
- [Location](./26_Location.md) - lokalizacja elementów

---

## Źródła i Odnośniki

- **Revit API:** Geometry API
- **Face:** Powierzchnie elementów
- **Edge:** Krawędzie geometrii

---

## Data Utworzenia Dokumentacji

**Ostatnia aktualizacja:** 2025-11-12
**Status:** Kompletna dokumentacja
