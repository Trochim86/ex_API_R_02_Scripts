# Extensible Storage

## Metadata
- **Plik źródłowy:** `Extensible+Storage+`
- **Typ:** C#
- **Kategoria:** Przechowywanie Danych
- **Numer:** 29

## Opis

Implementacja Extensible Storage do przechowywania niestandardowych danych w elementach Revit.

## Główne komponenty i funkcje

### Metody

- `ExtensibleStorage_SetData()` - metoda do wykonania operacji
- `ExtensibleStorage_GetData()` - metoda do wykonania operacji

## Użyte klasy i interfejsy

### Klasy Revit API
- `DisplayUnitType`
- `Document`
- `Element`
- `Entity`
- `Field`
- `Line`
- `Schema`
- `SchemaBuilder`
- `TaskDialog`
- `Transaction`
- `UIDocument`
- `UnitType`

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

1. Przechowywanie metadanych w elementach
2. Rozszerzanie funkcjonalności rodzin
3. Integracja z bazami danych zewnętrznymi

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
public void ExtensibleStorage_SetData()
		{			
			string schemaName = "PurchasingInfo";
			
			// check to see if schema exists
			Schema mySchema = Schema.ListSchemas().FirstOrDefault(q => q.SchemaName == schemaName);
			
			// if schema doesn't exist, create it
			if (mySchema == null)
			{
				Guid myGuid = new Guid("1f5f9bf4-8760-457f-80e6-348740730775");
				SchemaBuilder sb = new SchemaBuilder(myGuid);
				sb.SetSchemaName(schemaName);
				
				// add fields (properties) to schema, defining the name and data type for each field
				FieldBuilder fbCost = sb.AddSimpleField("Cost",typeof(Int32));
				FieldBuilder fbShippingWeight = sb.AddSimpleField("ShippingWeight",typeof(double));
				// set the Unit Type of the Shipping Weight
				fbShippingWeight.SetUnitType(UnitType.UT_Mass);
				
				// conclude the creation of the schema
				mySchema = sb.Finish();
			}
			
			// create entity of schema (like an instance of a class)
			Entity myEntity = new Entity(mySchema);
			
			// get the fields from the schema
			Field myCostField = mySchema.GetField("Cost");
			Field myShipWeightField = mySchema.GetField("ShippingWeight");
			
			// set value for this entity for each field
			myEntity.Set<Int32>(myCostField, 125);
			myEntity.Set<double>(myShipWeightField, 1, DisplayUnitType.DUT_KILOGRAMS_MASS);
		
			// prompt user to select an element
			Document doc = this.ActiveUIDocument.Document;
			UIDocument uidoc = this.ActiveUIDocument;
			Element element = doc.GetElement(uidoc.Selection.PickObject(ObjectType.Element));
			
			// store the data in the element
			using (Transaction t = new Transaction(doc,"Store Data"))
			{
				t.Start();
				element.SetEntity(myEntity);
				t.Commit();
			}
		}
		
		// add a using statement for the Autodesk.Revit.DB.ExtensibleStorage namespace
		public void ExtensibleStorage_GetData()
		{
			// get the schema with ListSchemas
			string schemaName = "PurchasingInfo";
			Schema mySchema = Schema.ListSchemas().FirstOrDefault(q => q.SchemaName == schemaName);
			
			// diagnostics in the event that the desired schema was not found
			if (mySchema == null)
			{
				string allSchema = "";
				foreach (Schema s in Schema.ListSchemas())
				{
					allSchema += s.SchemaName + Environment.NewLine;
				}
				TaskDialog.Show("error","Schema not found " + schemaName);
				TaskDialog.Show("All Schemas",allSchema);
				return;
			}
			
			// get the fields from the schema
			Field myCostField = mySchema.GetField("Cost");
			Field myShipWeightField = mySchema.GetField("ShippingWeight");
			
			// prompt user to select an element
			Document doc = this.ActiveUIDocument.Document;
			UIDocument uidoc = this.ActiveUIDocument;
			Element element = doc.GetElement(uidoc.Selection.PickObject(ObjectType.Element));
			
			// get the entity from the element
			Entity myEntity = element.GetEntity(mySchema);
			
			// get the data from the entity
			Int32 cost = myEntity.Get<Int32>("Cost");
			double weight = myEntity.Get<double>(myShipWeightField, DisplayUnitType.DUT_POUNDS_MASS);
			
			TaskDialog.Show(schemaName,cost + Environment.NewLine + weight);
		}
```

---

**Data aktualizacji:** 2025-11-12
**Wersja dokumentacji:** 1.0
