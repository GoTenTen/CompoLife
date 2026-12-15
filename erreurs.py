class PCError(Exception):
    """Base de toutes les erreurs du projet : permet de les attraper d'un coup
    (except PCError) sans masquer les vrais bugs Python (TypeError, etc.)."""


#----------------------------Erreurs provoquant un remplacement----------------------------
class ReplacementError(PCError):
    """Famille des problèmes qui justifient le remplacement du PC entier."""

class OutdatedError(ReplacementError):
    """PC plus vieux que le seuil d'amortissement : à remplacer."""

class FailureError(ReplacementError):
    """Nombre de pannes atteignant MAX_FAILURES : fiabilité insuffisante."""

class RepairCostError(ReplacementError):
    """Coût cumulé des réparations atteignant MAX_REPAIR_RATIO du prix d'achat :
    réparer ne vaut plus le coup."""

class WarrantyError(ReplacementError):
    """Garantie expirée. Critère aggravant : à combiner avec d'autres dans decide()."""


#----------------------------Erreurs concernant l'état d'un composant----------------------------
class ComponentError(PCError):
    """Famille des problèmes réglables en changeant un composant, sans remplacer le PC."""

class RAMError(ComponentError):
    """RAM inférieure à MIN_RAM_GO : mémoire insuffisante pour les usages actuels."""

class BatteryError(ComponentError):
    """Capacité de batterie sous MIN_BATTERY_HEALTH de l'origine : batterie à remplacer."""

class PsuOverloadError(ComponentError):
    """Alimentation chargée au-delà de MAX_PSU_LOAD : chauffe et usure accélérée."""

class PsuUnderpoweredError(ComponentError):
    """Besoin en puissance supérieur à la puissance de l'alimentation : risque d'instabilité."""

class PsuAgeError(ComponentError):
    """Alimentation plus vieille que MAX_PSU_AGE : composants internes usés."""