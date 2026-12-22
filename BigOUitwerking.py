# Schat per opdracht de tijdscomplexiteit in met Big O-notatie.
# Noteer je antwoord en een korte uitleg als Python-commentaar.

# =============================================
# Opdracht 1 – Maximumwaarde zoeken
# Zoekt het grootste getal in een lijst met minimaal één element.
def vind_max(lijst):
    max_waarde = lijst[0]
    for nummer in lijst:
        if nummer > max_waarde:
            max_waarde = nummer
    return max_waarde

# Uitwerking: O(n)
# De functie doorloopt alle n elementen van de lijst één keer.
# Per element is er één vergelijking en soms een toewijzing.
# Als de lijst twee keer zo groot wordt, zijn er twee keer zoveel iteraties.
# De functie stopt niet eerder: zowel best case als worst case is O(n).


# =============================================
# Opdracht 2 – Bubble sort
# Sorteert een lijst van klein naar groot door aangrenzende elementen te vergelijken en zo nodig te verwisselen.
def bubble_sort(lijst):
    n = len(lijst)
    for i in range(n):
        for j in range(0, n-i-1):
            if lijst[j] > lijst[j+1]:
                lijst[j], lijst[j+1] = lijst[j+1], lijst[j]
    return lijst

# Uitwerking: O(n²)
# De binnenste loop voert eerst n - 1 vergelijkingen uit, dan n - 2,
# enzovoort. In totaal zijn dat n * (n - 1) / 2 vergelijkingen.
# Hoewel de binnenste loop korter wordt, groeit het aantal vergelijkingen
# kwadratisch. Constante factoren en kleinere termen laten we bij Big O weg.
# Ook een al gesorteerde lijst wordt volledig verwerkt door deze versie.


# =============================================
# Opdracht 3 – Controleren of een lijst gesorteerd is
# Controleert of de getallen in een lijst in oplopende volgorde staan (gelijke waarden zijn toegestaan).
def is_gesorteerd(lijst):
    for i in range(1, len(lijst)):
        if lijst[i] < lijst[i - 1]:
            return False
    return True

# Uitwerking: O(n) in het slechtste geval, O(1) in het beste geval.
# Als de lijst gesorteerd is, controleert de functie alle opeenvolgende paren
# (n - 1 vergelijkingen). Hetzelfde geldt als de eerste fout pas aan het eind zit.
# Zijn de eerste twee getallen al verkeerd geordend, dan stopt de functie direct.
# Hoeveel werk nodig is, hangt dus ook af van de volgorde van de gegevens.


# =============================================
# Opdracht 4 – Twee getallen met een gegeven som vinden
# Zoekt twee getallen op verschillende posities die samen het opgegeven doel vormen.
def vind_paar(lijst, doel):
    for i in range(len(lijst)):
        for j in range(i + 1, len(lijst)):
            if lijst[i] + lijst[j] == doel:
                return (lijst[i], lijst[j])
    return None

# Uitwerking: O(n²) in het slechtste geval, O(1) in het beste geval.
# Als er geen geschikt paar is, worden alle mogelijke paren gecontroleerd:
# n * (n - 1) / 2. Het aantal groeit kwadratisch met de lengte van de lijst.
# Als het eerste paar al voldoet, stopt de functie meteen.
#
# Verdiepingsvraag: gebruik een set om eerder bekeken getallen bij te houden.
# Bij ieder getal x controleer je of doel - x al in de set zit. Controleer
# dit voordat je x toevoegt, zodat je niet dezelfde positie twee keer gebruikt.
# Daarmee doorloop je de lijst één keer en kost het opzoeken gemiddeld O(1).
# De totale tijdscomplexiteit wordt gemiddeld O(n), met maximaal O(n) extra geheugen.
