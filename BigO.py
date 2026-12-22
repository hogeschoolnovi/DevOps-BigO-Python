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

# Jouw antwoord:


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

# Jouw antwoord:


# =============================================
# Opdracht 3 – Controleren of een lijst gesorteerd is
# Controleert of de getallen in een lijst in oplopende volgorde staan (gelijke waarden zijn toegestaan).
def is_gesorteerd(lijst):
    for i in range(1, len(lijst)):
        if lijst[i] < lijst[i - 1]:
            return False
    return True

# Jouw antwoord:


# =============================================
# Opdracht 4 – Twee getallen met een gegeven som vinden
# Zoekt twee getallen op verschillende posities die samen het opgegeven doel vormen.
def vind_paar(lijst, doel):
    for i in range(len(lijst)):
        for j in range(i + 1, len(lijst)):
            if lijst[i] + lijst[j] == doel:
                return (lijst[i], lijst[j])
    return None

# Jouw antwoord:
