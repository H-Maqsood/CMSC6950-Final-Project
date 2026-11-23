
def earthquake_energy(magnitude):
    """Estimate earthquake energy in joules from magnitude.

    Parameters
    ----------
    magnitude : float
        Earthquake magnitude.

    Returns
    -------
    float
        Approximate energy in joules.
    """
    return 10 ** (1.5 * magnitude + 4.8)


if __name__ == "__main__":
    magnitude = 5.0
    energy = earthquake_energy(magnitude)

    print(f"Earthquake magnitude: {magnitude}")
    print(f"Estimated energy: {energy:.2e} joules")
