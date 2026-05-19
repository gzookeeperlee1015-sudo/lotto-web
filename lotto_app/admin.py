from django.contrib import admin

# Register your models here.
import random
from django.contrib import admin
from .models import Draw, Ticket

@admin.register(Draw)
class DrawAdmin(admin.ModelAdmin):
    list_display = ('round_number', 'draw_date', 'winning_numbers', 'bonus_number')
    actions = ['draw_winning_numbers']

    @admin.action(description='선택한 회차의 당첨 번호 추첨하기 (추첨 로직 실행)')
    def draw_winning_numbers(self, request, queryset):
        for draw in queryset:
            if not draw.winning_numbers:
                # 1~45 중 7개의 번호 추출 (6개 당첨번호 + 1개 보너스)
                drawn = random.sample(range(1, 46), 7)
                draw.winning_numbers = ','.join(map(str, sorted(drawn[:6])))
                draw.bonus_number = drawn[6]
                draw.save()
                
                # 해당 회차의 모든 티켓 당첨 여부 업데이트 로직 (간략화)
                tickets = Ticket.objects.filter(draw=draw)
                win_nums = set(drawn[:6])
                for ticket in tickets:
                    user_nums = set(map(int, ticket.numbers.split(',')))
                    match_count = len(win_nums & user_nums)
                    
                    if match_count == 6: ticket.prize_rank = 1
                    elif match_count == 5 and draw.bonus_number in user_nums: ticket.prize_rank = 2
                    elif match_count == 5: ticket.prize_rank = 3
                    elif match_count == 4: ticket.prize_rank = 4
                    elif match_count == 3: ticket.prize_rank = 5
                    else: ticket.prize_rank = 0 # 낙첨
                    
                    ticket.save()
                    
        self.message_user(request, "추첨이 성공적으로 완료되었으며 등수가 업데이트되었습니다.")

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('user', 'draw', 'numbers', 'is_auto', 'created_at', 'prize_rank')
    list_filter = ('draw', 'is_auto', 'prize_rank')