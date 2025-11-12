# Make Lines

## Metadata
- **Plik źródłowy:** `Make+Lines+`
- **Typ:** C#
- **Kategoria:** Tworzenie Geometrii
- **Numer:** 06

## Opis

Skrypt do tworzenia linii modelowych w projekcie Revit. Implementuje funkcjonalność tworzenia linii 3D z automatyczną obsługą płaszczyzn szkicowych i normalizacją wektorów.

## Główne komponenty i funkcje

### Metody

- `MakeLines()` - metoda do wykonania operacji
- `MakeLine()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `Curve`
- `Document`
- `Family`
- `Line`
- `ModelLine`
- `Plane`
- `SketchPlane`
- `TaskDialog`
- `Transaction`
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

1. Tworzenie linii pomocniczych do modelowania
2. Wizualizacja osi konstrukcyjnych
3. Generowanie pomocniczej geometrii referencyjnej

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
public void MakeLines()
		{
			Document doc = this.ActiveUIDocument.Document;
			using (Transaction t = new Transaction(doc, "Make Lines"))
			{
				t.Start();
				MakeLine(doc, new XYZ(10,0,0), new XYZ(40,0,0));
				MakeLine(doc, new XYZ(0,10,0), new XYZ(0,20,0));
				MakeLine(doc, new XYZ(10,50,10), new XYZ(30,10,30));
			    MakeLine(doc, XYZ.Zero, XYZ.Zero);
				t.Commit();
			}
		}
		
		private ModelLine MakeLine(Document doc, XYZ ptA, XYZ ptB)
		{
			ModelLine modelLine = null;
			double distance = ptA.DistanceTo(ptB);
			if (distance < 0.01)
			{
				TaskDialog.Show("Error", "distance = " + distance);
				return modelLine;
			}
			
	         // compute vector that is normal to the vectors of the two input points
	         XYZ norm = ptA.CrossProduct(ptB);
	         if (norm.GetLength() == 0)
	         {
	         	XYZ aSubB = ptA.Subtract(ptB);
	         	XYZ aSubBcrossZ = aSubB.CrossProduct(XYZ.BasisZ);
	         	double crossLength = aSubBcrossZ.GetLength();
	         	if (crossLength == 0)
	         		norm = XYZ.BasisY;
	         	else
		         	norm = XYZ.BasisZ;
	         }
	         
	         TaskDialog.Show("Info",
	                         ptA.ToString() + "\n" +
	                         ptB.ToString() + 
	                         "\nCross = " + ptA.CrossProduct(ptB) +
	                         "\nNormal = " + norm.ToString());
	         
	         // create sketch plane
	         Plane plane = doc.Application.Create.NewPlane(norm, ptB);
	         SketchPlane skplane = SketchPlane.Create(doc, plane);
	         
	         Line line = Line.CreateBound(ptA, ptB);
	         
	         if (doc.IsFamilyDocument)
	         	modelLine = doc.FamilyCreate.NewModelCurve(line, skplane) as ModelLine;
	         else
	         	modelLine = doc.Create.NewModelCurve(line, skplane) as ModelLine;
	         
	         if (modelLine == null)
	         	TaskDialog.Show("Error", "Model line = null");
	         
	         return modelLine;
	      }
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
