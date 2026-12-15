#-------------------------------------------------IMPORTS-------------------------------------------------
from datetime import date

#----------------------------------------------CONSTANTES-------------------------------------------------
MAX_FAILURES=3
MAX_REPAIR_RATIO=0.5
MIN_BATTERY_HEALTH = 0.6
MAX_PSU_LOAD = 0.8
MAX_PSU_AGE = 7
MIN_RAM_GO=16

#-------------------------------------------------PARENT-------------------------------------------------
class PC:
    def __init__(self, name, purchase_date, warranty, n_failure, cost, repair_cost,
                cpu, gpu, ram, n_ram, ram_go, screen, storage_go, type_storage, n_drives):
        self.name = name
        self.purchase_date = purchase_date
        self.warranty = warranty
        self.n_failure = n_failure
        self.cost = cost
        self.repair_cost = repair_cost
        self.cpu = cpu
        self.gpu = gpu
        self.ram = ram
        self.n_ram = n_ram
        self.ram_go = ram_go
        self.screen = screen
        self.storage_go = storage_go
        self.type_storage = type_storage
        self.n_drives = n_drives

    def __str__(self):
        return f"{type(self).__name__} {self.name}"

    def check_date(self):
        age = (date.today() - self.purchase_date).days / 365.25 #365.25 pour pendre en compte les années bissextiles
        if age >= 5:
            print(f"Pc date de 5 ans, changer") #Return une class "OutdatedExceptionError" pour continuer dans de la POO

    def check_warranty(self):
        if date.today() > self.warranty:
            too_late = (date.today() - self.warranty).days
            print(f"Le PC : {self.name} hors garantie depassé de {too_late} jours")

    def check_failures(self):
        if self.n_failure >= MAX_FAILURES:
            print(f"Le PC : {self.name} a subi {self.n_failure} pannes (seuil : {MAX_FAILURES}), fiabilité insuffisante")
        if self.repair_cost / self.cost >= MAX_REPAIR_RATIO:
            print(f"Le PC : {self.name} a coûté {self.repair_cost} € en réparations, soit {self.repair_cost / self.cost:.0%} de son prix d'achat (seuil : {MAX_REPAIR_RATIO:.0%})")

    def check_ram_go(self):
        if self.ram_go < MIN_RAM_GO:
            print(f"Le PC : {self.name} n'a que {self.ram_go} Go de RAM (minimum : {MIN_RAM_GO} Go), mémoire insuffisante pour les usages actuels")

#-------------------------------------------------ENFANTS-------------------------------------------------
class Laptop(PC):
    def __init__(self, battery_design_capacity, battery_current_capacity, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.battery_design_capacity = battery_design_capacity
        self.battery_current_capacity = battery_current_capacity

    def check_battery(self):
        battery_health = self.battery_current_capacity / self.battery_design_capacity
        if battery_health <= MIN_BATTERY_HEALTH:
            print(f"Le PC : {self.name} a une batterie à {battery_health:.0%} de sa capacité d'origine (seuil : {MIN_BATTERY_HEALTH:.0%}), batterie à remplacer")


class Desktop(PC):
    def __init__(self, psu_purchase_date, psu_power, desktop_psu_need, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.psu_purchase_date = psu_purchase_date
        self.psu_power = psu_power
        self.desktop_psu_need = desktop_psu_need

        def check_psu(self):
            psu_load = self.desktop_psu_need / self.psu_power
            if psu_load > 1:
                print(f"Le PC : {self.name} demande {self.desktop_psu_need} W pour une alimentation de {self.psu_power} W, puissance insuffisante, risque d'instabilité")

            elif psu_load >= MAX_PSU_LOAD:
                print(f"Le PC : {self.name} sollicite son alimentation à {psu_load:.0%} ({self.desktop_psu_need} W sur {self.psu_power} W, seuil : {MAX_PSU_LOAD:.0%}), alimentation sous-dimensionnée")

            psu_age = (date.today() - self.psu_purchase_date).days / 365.25
            if psu_age >= MAX_PSU_AGE:
                print(f"Le PC : {self.name} a une alimentation de {psu_age:.1f} ans (seuil : {MAX_PSU_AGE} ans), alimentation à remplacer")
