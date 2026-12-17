class Planet:
    def __init__(self, name, planet_type, star):
        if not all(isinstance(value, str) for value in (name, planet_type, star)):
            raise TypeError("name, planet_type, and star must be strings")

        if not all(value.strip() for value in (name, planet_type, star)):
            raise ValueError("name, planet_type, and star must be non-empty strings")

        self.name = name.strip()
        self.planet_type = planet_type.strip()
        self.star = star.strip()

    def orbit(self):
        return f"{self.name} is orbiting around {self.star}..."

    def __str__(self):
        return (
            f"Planet: {self.name} | "
            f"Type: {self.planet_type} | "
            f"Star: {self.star}"
        )


planet_1 = Planet("Mars", "terrestrial", "Sol")
planet_2 = Planet("Jupiter", "gas giant", "Sol")
planet_3 = Planet("Neptune", "ice giant", "Sol")

print(planet_1)
print(planet_2)
print(planet_3)

print(planet_1.orbit())
print(planet_2.orbit())
print(planet_3.orbit())
