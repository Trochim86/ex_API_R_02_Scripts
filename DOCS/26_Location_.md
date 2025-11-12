# Location

## Metadata
- **Plik źródłowy:** `Location+`
- **Typ:** C#
- **Kategoria:** Geometria
- **Numer:** 26

## Opis

Uniwersalne narzędzie do odczytu lokalizacji elementów (LocationPoint i LocationCurve) z analizą kierunków.

## Główne komponenty i funkcje

### Metody

- `location()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `Curve`
- `Document`
- `Element`
- `Line`
- `Location`
- `LocationCurve`
- `LocationPoint`
- `TaskDialog`
- `UIDocument`
- `XYZ`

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

1. Odczyt pozycji elementów
2. Analiza orientacji elementów
3. Obliczanie odległości między elementami

## Szczegóły implementacji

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

⚠ **Wątkowość UI** - operacje UI muszą być wykonywane w głównym wątku Revit

## Kod źródłowy

```csharp
public void location()
		{
			Document doc = this.ActiveUIDocument.Document;
			UIDocument uidoc = this.ActiveUIDocument;
			Element e = doc.GetElement(uidoc.Selection.PickObject(ObjectType.Element));
			
			Location location = e.Location;
			
			if (location is LocationCurve)
			{
				LocationCurve lc = location as LocationCurve;
				Curve c = lc.Curve;
				XYZ end0 = c.GetEndPoint(0);
				XYZ end1 = c.GetEndPoint(1);
				TaskDialog.Show("Curve endpoints", end0.ToString() + Environment.NewLine + end1.ToString());
				if (c is Line)
				{
					Line line = c as Line;
					//TaskDialog.Show("Direction", line.Direction.ToString());
				}
				else
				{
					Transform t = c.ComputeDerivatives(0.5, true);
					XYZ tangent = t.BasisX;
					XYZ tangentNormal = tangent.Normalize();
					//TaskDialog.Show("Direction", tangent.ToString() + Environment.NewLine + tangentNormal.ToString());
				}
				
			}
			else
			{
				LocationPoint lp = location as LocationPoint;
				XYZ point = lp.Point;
				TaskDialog.Show("Point",point.ToString());
			}
		}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
