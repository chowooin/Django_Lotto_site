from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Draw(models.Model):
    round_no = models.PositiveIntegerField(unique=True)
    numbers = models.CharField(max_length=20)
    bonus = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(45)]
    )
    draw_date = models.DateField()

    def winning_set(self):
        return {int(x) for x in self.numbers.split(",")}

    def __str__(self):
        return f"{self.round_no}회차"

class Ticket(models.Model):
    class PurchaseType(models.TextChoices):
        MANUAL = "MANUAL", "수동"
        AUTO = "AUTO", "자동"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    round_no = models.PositiveIntegerField()
    numbers = models.CharField(max_length=20)
    purchase_type = models.CharField(max_length=6, choices=PurchaseType.choices)
    price = models.PositiveIntegerField(default=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    def numbers_set(self):
        return {int(x) for x in self.numbers.split(",")}

    def match_result(self, draw: Draw):
        s = self.numbers_set()
        hit = len(s & draw.winning_set())
        bonus_hit = (draw.bonus in s)
        if hit == 6: return 1
        if hit == 5 and bonus_hit: return 2
        if hit == 5: return 3
        if hit == 4: return 4
        if hit == 3: return 5
        return 0