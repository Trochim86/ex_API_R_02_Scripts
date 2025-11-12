# Element Intersect Element

## Metadata
- **Plik źródłowy:** `Element+Intersect+Element`
- **Typ:** C#
- **Kategoria:** Geometria i Analiza
- **Numer:** 09

## Opis

Zaawansowany skrypt wyszukiwania najbliższych kolumn przy użyciu geometrii bryłowej i filtrów przecięć przestrzennych z wizualizacją AVF.

## Główne komponenty i funkcje

### Metody

- `NearestColumn_ElementIntersectsSolid()` - metoda do wykonania operacji
- `PaintSolid()` - metoda do wykonania operacji
- `CreateAVFDisplayStyle()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `BuiltInCategory`
- `Curve`
- `Document`
- `Element`
- `ElementId`
- `ElementIntersectsSolidFilter`
- `Face`
- `Family`
- `FamilyInstance`
- `Field`
- `FilteredElementCollector`
- `Line`
- `Schema`
- `Solid`
- `TaskDialog`
- `Transaction`
- `UIDocument`
- `View`
- `XYZ`

### Klasy własne
Brak własnych klas.

### Implementowane interfejsy
Brak zaimplementowanych interfejsów.

## Namespaces

```csharp
Autodesk.Revit.DB.Analysis
```

## Parametry i wartości zwracane

Brak formalnych parametrów wejściowych/wyjściowych.

## Przypadki użycia

1. Znajdowanie najbliższych elementów konstrukcyjnych
2. Analiza kolizji w modelu
3. Wizualizacja stref wpływu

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

### Kolekcjonowanie elementów
Wykorzystuje `FilteredElementCollector` do efektywnego wyszukiwania elementów:
- Filtrowanie po klasie (`OfClass`)
- Filtrowanie po kategorii (`OfCategory`)
- Użycie LINQ do dalszego przetwarzania wyników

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
using Autodesk.Revit.DB.Analysis;

		public void NearestColumn_ElementIntersectsSolid()
		{
			Document doc = this.ActiveUIDocument.Document;
			Application app = this.Application;
			UIDocument uidoc  = this.ActiveUIDocument;
			
			XYZ xyzOfInterest = new XYZ(0,0,0);
			
	        // Use the standard global coordinate system as a frame, translated to the sphere centre.
            Frame frame = new Frame(xyzOfInterest, XYZ.BasisX, XYZ.BasisY, XYZ.BasisZ);
            
            bool foundColumns = false;
            double limit = 100;
            for (double radius = 1; radius < limit; radius = radius + 3.0)
            {
	            // Create a vertical half-circle loop in the frame location.
	            CurveLoop halfCircle = new CurveLoop();
	            Arc arc = app.Create.NewArc(
	            		xyzOfInterest.Subtract(XYZ.BasisZ.Multiply(radius)),
                       	xyzOfInterest.Add(XYZ.BasisZ.Multiply(radius)),
                       	xyzOfInterest.Add(XYZ.BasisX.Multiply(radius)));
	            halfCircle.Append(arc);
	            
	            Line line = app.Create.NewLineBound(arc.get_EndPoint(1), arc.get_EndPoint(0));
	            halfCircle.Append(line);
	
	            List<CurveLoop> loops = new List<CurveLoop>(1);
	            loops.Add(halfCircle);
	
	            Solid solid = GeometryCreationUtilities.CreateRevolvedGeometry(frame, loops, 0, 2 * Math.PI);
	            
	            PaintSolid(doc, solid, 1.0);
	            
	            IEnumerable<Element> columns = new FilteredElementCollector(doc)
	            	.OfClass(typeof(FamilyInstance))
	            	.OfCategory(BuiltInCategory.OST_StructuralColumns)
	            	.WherePasses(new ElementIntersectsSolidFilter(solid));
	            
	            if (columns.Count() > 0)
	            {
	            	SelElementSet selSet = SelElementSet.Create();
	            	foreach (Element e in columns)
	            	{
						selSet.Add(e);
	            	}
					uidoc.Selection.Elements = selSet;
					uidoc.RefreshActiveView();
					foundColumns = true;
					TaskDialog.Show("Info","Found " + columns.Count() + " column(s) within " + radius + " feet of point " + xyzOfInterest.ToString());
	            	break;
	            }
            }
            
            if (!foundColumns)
            {
            	TaskDialog.Show("Error", "No columns found within " + limit + " feet.");
            }
		}
		
		public static void PaintSolid( Document doc, Solid solid, double value )
        {
          Application app = doc.Application;
          View view = doc.ActiveView;

          if( view.AnalysisDisplayStyleId == ElementId.InvalidElementId )
          {
            CreateAVFDisplayStyle( doc, view );
          }

          SpatialFieldManager sfm = SpatialFieldManager.GetSpatialFieldManager( view );
          if( sfm == null ) sfm = SpatialFieldManager.CreateSpatialFieldManager( view, 1 );
          sfm.Clear();

            IList<int> results = sfm.GetRegisteredResults();

            AnalysisResultSchema resultSchema1 = new AnalysisResultSchema( "PaintedSolid2", "Description" );
            int schemaId = sfm.RegisterResult( resultSchema1 );

          foreach( Face face in solid.Faces )
          {
            int idx = sfm.AddSpatialFieldPrimitive( face, Transform.Identity );

            IList<UV> uvPts = new List<UV>();
            List<double> doubleList = new List<double>();
            IList<ValueAtPoint> valList = new List<ValueAtPoint>();
            BoundingBoxUV bb = face.GetBoundingBox();
            uvPts.Add( bb.Min );
            doubleList.Add( value );
            valList.Add( new ValueAtPoint( doubleList ) );
            FieldDomainPointsByUV pnts = new FieldDomainPointsByUV( uvPts );
            FieldValues vals = new FieldValues( valList );

            sfm.UpdateSpatialFieldPrimitive( idx, pnts, vals, schemaId );
          }
          
          UIDocument uidoc = new UIDocument(doc);
          uidoc.RefreshActiveView();
        }
		
		private static void CreateAVFDisplayStyle(Document doc, View view)
        {
            Transaction t = new Transaction(doc, "Create AVF style");
            t.Start();
            AnalysisDisplayColoredSurfaceSettings coloredSurfaceSettings = new AnalysisDisplayColoredSurfaceSettings();
            coloredSurfaceSettings.ShowGridLines = true;
            AnalysisDisplayColorSettings colorSettings = new AnalysisDisplayColorSettings();
            AnalysisDisplayLegendSettings legendSettings = new AnalysisDisplayLegendSettings();
            legendSettings.ShowLegend = false;
            string name = "Paint Solid";
            AnalysisDisplayStyle analysisDisplayStyle = new FilteredElementCollector(doc).OfClass(typeof(AnalysisDisplayStyle)).Cast<AnalysisDisplayStyle>().FirstOrDefault(q => q.Name == name);
            if (analysisDisplayStyle == null)
                analysisDisplayStyle = AnalysisDisplayStyle.CreateAnalysisDisplayStyle(doc, name, coloredSurfaceSettings, colorSettings, legendSettings);

            view.AnalysisDisplayStyleId = analysisDisplayStyle.Id;
            t.Commit();
        }
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
