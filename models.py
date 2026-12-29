from config import MIN_PRICE


class Bike:
    def __init__(self, number, station, minutes):
        if not number:
            raise ValueError("Велосипед нөмірі бос болмауы керек")

        self._number = number
        self._station = station
        self._minutes = minutes

    def __str__(self):
        """Велосипед туралы ақпаратты мәтін түрінде қайтарады."""
        return (
            f"Велосипед: {self._number}\n"
            f"Станция: {self._station}\n"
            f"Уақыты: {self._minutes} минут"
        )

    def price(self):
        return max(MIN_PRICE, self._minutes)