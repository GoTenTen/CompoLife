from datetime import date
from ordinateurs import Desktop, Laptop

# Desktop de test : valeurs choisies pour déclencher certaines règles
# (machine de plus de 5 ans, garantie expirée, PSU juste suffisante) et pas d'autres,
# afin de vérifier les deux cas.
desktop_test = Desktop(
    name="PC-COMPTA-01",
    purchase_date=date(2021, 3, 15),     # plus de 5 ans → règle d'âge déclenchée
    warranty=date(2024, 3, 15),          # expirée
    n_failure=3,
    cost=900.0,
    repair_cost=450.0,                   # 50 % de cost → pile sur le seuil : teste > contre >=
    cpu="i5-10400",
    gpu="GTX 1650",
    ram="DDR4",
    n_ram=2,
    ram_go=8,
    screen="24 pouces",
    storage_go=512,
    type_storage="HDD",
    n_drives=1,
    psu_purchase_date=date(2021, 3, 15),
    psu_power=500,
    desktop_psu_need=450,                # 90 % de la puissance utilisée → marge faible
)

# Laptop de test : plus récent, sous garantie, peu de pannes,
# mais batterie usée → seule la règle batterie doit se déclencher.
laptop_test = Laptop(
    name="PORTABLE-RH-01",
    purchase_date=date(2023, 9, 1),
    warranty=date(2026, 9, 1),           # expirée depuis peu : teste la comparaison à date.today()
    n_failure=1,
    cost=1100.0,
    repair_cost=90.0,
    cpu="Ryzen 5 7530U",
    gpu="Radeon intégrée",               # pas de GPU dédié : chaîne libre, aucun calcul dessus
    ram="DDR4",
    n_ram=1,
    ram_go=16,
    screen="15,6 pouces",
    storage_go=512,
    type_storage="SSD",
    n_drives=1,
    battery_design_capacity=50000,       # mWh d'origine
    battery_current_capacity=27000,      # 54 % → sous un seuil de 60 %
)

# Vérification rapide que chaque valeur est arrivée dans le bon attribut
print(desktop_test.cpu, desktop_test.psu_power)
print(laptop_test.cpu, laptop_test.battery_current_capacity)

desktop_test.check_date()  # achat 2021 → doit afficher le message
laptop_test.check_date()

desktop_test.check_warranty()

