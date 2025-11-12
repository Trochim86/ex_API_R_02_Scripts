# Make Lines

**Lokalizacja pliku:** `Make+Lines+`
**Typ:** Kod C#
**Kategoria:** Tworzenie i Edycja Geometrii

---

## Opis

Skrypt demonstruje tworzenie linii modelu w Revit z obsługą złożonej geometrii. Obsługuje linię zwykłą, przypadki specjalne oraz obliczanie normalnych do płaszczyzny.

---

## Główne Komponenty

### `MakeLines()`
Tworzy kilka linii modelu.

**Logika:**
1. Definiuje punkty w przestrzeni
2. Dla każdej linii oblicza płaszczyznę
3. Używa `MakeLine()` do tworzenia

### `MakeLine()`
Pomocnicza metoda z walidacją geometrii.

**Logika:**
1. Sprawdza czy punkty są różne
2. Oblicza normalną do płaszczyzny
3. Tworzy SketchPlane
4. Tworzy ModelLine

**Kod przykładowy:**
```csharp
Line line = Line.CreateBound(pt1, pt2);
XYZ normal = line.Direction.CrossProduct(XYZ.BasisZ);
Plane plane = Plane.Create(normal, pt1);
SketchPlane skPlane = SketchPlane.Create(doc, plane);
doc.Create.NewModelCurve(line, skPlane);
```

---

## Użyte Klasy i Interfejsy

| Klasa | Opis |
|-------|------|
| `Line` | Geometria liniowa |
| `ModelCurve` | Linia modelu |
| `SketchPlane` | Płaszczyzna szkicu |
| `Plane` | Płaszczyzna matematyczna |
| `XYZ` | Punkt/wektor 3D |

---

## Namespaces

```csharp
using Autodesk.Revit.DB;
using Autodesk.Revit.DB.Geometry;
```

---

## Przypadki Specjalne

| Przypadek | Obsługa |
|-----------|---------|
| Punkty kolinearne | Pominięcie |
| Linia równoległa do Z | Specjalna normalna |
| Dokumenty rodzinne | Obsługa różna niż projekt |

---

## Parametry

### `MakeLine(XYZ pt1, XYZ pt2)`
| Parametr | Typ | Opis |
|----------|-----|------|
| `pt1` | XYZ | Punkt początkowy |
| `pt2` | XYZ | Punkt końcowy |
| **Zwrot** | void | - |

---

## Przypadki Użycia

1. **Tworzenie geometrii pomocniczej** - linie do analizy
2. **Wizualizacja** - wizualne reprezentacje danych
3. **Dokumentacja** - linie do rysunku

---

## Data Utworzenia Dokumentacji

**Ostatnia aktualizacja:** 2025-11-12
**Status:** Kompletna dokumentacja
