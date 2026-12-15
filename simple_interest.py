def calcular_interes_simple(principal: float, tasa_anual: float, tiempo_anos: float) -> float:
    """Calcula el interés simple dado el capital, la tasa anual y el tiempo en años."""
    if principal < 0 or tasa_anual < 0 or tiempo_anos < 0:
        raise ValueError("Los valores de capital, tasa y tiempo no pueden ser negativos.")
    return principal * tasa_anual * tiempo_anos


if _name_ == "_main_":
    interes = calcular_interes_simple(1000, 0.05, 2)
    print(f"Interés simple: {interes:.2f}")