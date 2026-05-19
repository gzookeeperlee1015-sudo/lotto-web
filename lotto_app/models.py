from django.db import models
from django.contrib.auth.models import User

class Draw(models.Model):
    round_number = models.IntegerField(unique=True, verbose_name="회차 번호")
    draw_date = models.DateTimeField(auto_now_add=True, verbose_name="추첨 일시")
    winning_numbers = models.CharField(max_length=50, blank=True, null=True, verbose_name="당첨 번호")
    bonus_number = models.IntegerField(blank=True, null=True, verbose_name="보너스 번호")

    def __str__(self):
        return f"{self.round_number}회차 추첨"

class Ticket(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="구매자")
    draw = models.ForeignKey(Draw, on_delete=models.CASCADE, verbose_name="추첨 회차")
    numbers = models.CharField(max_length=50, verbose_name="선택 번호")
    is_auto = models.BooleanField(default=True, verbose_name="자동 여부")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="구매 일시")
    prize_rank = models.IntegerField(blank=True, null=True, verbose_name="당첨 등수")

    def __str__(self):
        return f"{self.user.username} - {self.numbers} (회차: {self.draw.round_number})"