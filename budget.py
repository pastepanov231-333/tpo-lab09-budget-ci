from decimal import Decimal, ROUND_HALF_UP

class Budget:
    @staticmethod
    def add(amount, extra):
        return amount + extra

    @staticmethod
    def divide(amount, participants):
        if participants == 0:
            raise ZeroDivisionError("Число участников равно нулю")
        return (amount / participants).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )

    @staticmethod
    def fits(amount, limit):
        return amount <= limit
