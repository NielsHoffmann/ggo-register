# GGO-set van SensorThings Observations

Dit blok voegt de GGO-context (`indicator`, plangebied, gebiedstype, scenario en rekentijd) toe rond één of meer observaties die voldoen aan `geonovum-labs.ggo.core.sta-observation`. Het observatie-item is daardoor transitief een profiel van `ogc.api.sta.Observation`.

De set is invoer van de NO₂- en PM10-classificatieblokken. De classificatie leest meetwaarde, tijd, meetgrootheid, eenheid en herkomst rechtstreeks uit de SensorThings-structuur.
